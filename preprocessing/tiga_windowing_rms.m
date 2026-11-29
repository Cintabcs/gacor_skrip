%% 
% =========================================================
% Windowing + Ekstraksi Fitur RMS + Thresholding (Versi Perbaikan)
% =========================================================
% Pipeline:
%   1. Filter file hanya 20 file pengukuran utama (_HASIL.csv)
%   2. Windowing 200 ms, 50% overlap (100 ms step)
%   3. Ekstraksi RMS per window
%   4. Normalisasi berbasis nilai puncak kontraksi per pasien (Patient-level Max/MVC)
%      -> Mencegah noise lantai (deep block) teramplifikasi menjadi kontraksi palsu
%   5. Thresholding 65% (0.65) sesuai proposal & Sa'diah et al. (2025)
%   6. Komparasi otomatis dengan Ground Truth IDMed TOFscan
% =========================================================

clear; clc;

Fs          = 1000;
win_ms      = 200;                           % panjang window ms (200 sampel)
overlap_pct = 0.5;                           % 50% overlap (100 sampel)
threshold   = 0.65;                          % 65% sesuai proposal

win_samples  = round(win_ms * Fs / 1000);    % 200 sampel
step_samples = round(win_samples * (1 - overlap_pct)); % 100 sampel

% Penentuan path direktori otomatis
script_dir = fileparts(mfilename('fullpath'));
if isempty(script_dir)
    script_dir = 'D:\FILE SKRIPSI CINTA\inut\gacor_skrip\preprocessing';
end

prep_dir  = fullfile(script_dir, 'versi_B', 'matlab', 'output', 'data');
out_base  = fullfile(script_dir, 'versi_B', 'matlab', 'output', 'features');
out_data  = fullfile(out_base, 'data');
out_plots = fullfile(out_base, 'plots');

if ~exist(out_data,  'dir'); mkdir(out_data);  end
if ~exist(out_plots, 'dir'); mkdir(out_plots); end

% Keyword yang di-skip (bukan data utama)
skip_keywords = {'BACKUP', 'SEMPET', 'LATIHAN', 'TEST', 'COBA'};

% Ambil semua file di folder preprocessed data
all_files = dir(fullfile(prep_dir, '**', '*.csv'));
valid_files = [];

for i = 1:length(all_files)
    fname = all_files(i).name;
    fname_up = upper(fname);
    skip_flag = false;
    for k = 1:length(skip_keywords)
        if contains(fname_up, skip_keywords{k})
            skip_flag = true; break;
        end
    end
    if skip_flag; continue; end
    if ~contains(fname_up, '_HASIL')
        continue;
    end
    valid_files = [valid_files; all_files(i)]; %#ok<AGROW>
end

fprintf('Ditemukan %d file data utama yang valid.\n\n', length(valid_files));

% Ground Truth TOFscan Master Table (sesuai README.md & foto layar monitor TOFscan)
tof_map = containers.Map();
tof_map('P10_ANESTESI_HASIL.csv') = struct('Status','Baseline',         'TOF_Ratio',60, 'Label','Kontraksi');
tof_map('P10_DATA1_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');
tof_map('P10_DATA2_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');
tof_map('P10_DATA3_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');
tof_map('P10_DATA4_HASIL.csv')    = struct('Status','Moderate Block',   'TOF_Ratio',0,  'Label','Relaksasi');

tof_map('P11_ANESTESI_HASIL.csv') = struct('Status','Baseline',         'TOF_Ratio',95, 'Label','Kontraksi');
tof_map('P11_DATA1_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');
tof_map('P11_DATA2_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');
tof_map('P11_DATA3_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');
tof_map('P11_DATA4_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');

tof_map('P12_ANESTESI_HASIL.csv') = struct('Status','Baseline',         'TOF_Ratio',80, 'Label','Kontraksi');
tof_map('P12_DATA1_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');
tof_map('P12_DATA2_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');
tof_map('P12_DATA3_HASIL.csv')    = struct('Status','Moderate Block',   'TOF_Ratio',0,  'Label','Relaksasi');
tof_map('P12_DATA4_HASIL.csv')    = struct('Status','Partial Recovery', 'TOF_Ratio',37, 'Label','Kontraksi');

tof_map('P13_ANESTESI_HASIL.csv') = struct('Status','Baseline',         'TOF_Ratio',100,'Label','Kontraksi');
tof_map('P13_DATA1_HASIL.csv')    = struct('Status','Partial Recovery', 'TOF_Ratio',51, 'Label','Kontraksi');
tof_map('P13_DATA2_HASIL.csv')    = struct('Status','Partial Recovery', 'TOF_Ratio',36, 'Label','Kontraksi');
tof_map('P13_DATA3_HASIL.csv')    = struct('Status','Partial Recovery', 'TOF_Ratio',27, 'Label','Kontraksi');
tof_map('P13_DATA4_HASIL.csv')    = struct('Status','Deep Block',       'TOF_Ratio',0,  'Label','Relaksasi');

% =========================================================
% TAHAP 1: BACA SEMUA SINYAL & HITUNG RMS PER WINDOW
% =========================================================
n_files = length(valid_files);
all_sig   = cell(n_files, 1);
all_rms   = cell(n_files, 1);
all_time  = cell(n_files, 1);
all_pids  = cell(n_files, 1);
all_fnames= cell(n_files, 1);

for i = 1:n_files
    fname = valid_files(i).name;
    fpath = fullfile(valid_files(i).folder, fname);
    df    = readtable(fpath);
    sig   = df.Preprocessed_EMG;
    
    n_win   = floor((length(sig) - win_samples) / step_samples) + 1;
    rms_arr = zeros(n_win, 1);
    t_arr   = zeros(n_win, 1);
    
    for w = 1:n_win
        idx_start = (w-1)*step_samples + 1;
        idx_end   = idx_start + win_samples - 1;
        w_data    = sig(idx_start:idx_end);
        rms_arr(w)= sqrt(mean(w_data .^ 2));
        t_arr(w)  = (idx_start + win_samples/2 - 1) / Fs;
    end
    
    % Ekstrak ID Pasien (misal 'P10', 'P11', dst)
    parts = strsplit(fname, '_');
    pid   = parts{1};
    
    all_sig{i}    = sig;
    all_rms{i}    = rms_arr;
    all_time{i}   = t_arr;
    all_pids{i}   = pid;
    all_fnames{i} = fname;
end

% =========================================================
% TAHAP 2: HITUNG NILAI ACUAN KONTRAKSI (RMS_MAX) PER PASIEN
% =========================================================
% Nilai acuan normalisasi diambil dari nilai puncak aktivitas pasien tersebut (MVC/Peak Baseline),
% BUKAN dari nilai max lokal file deep block (agar derau diam tidak terbagi oleh dirinya sendiri).
unique_pids = unique(all_pids);
patient_max = containers.Map();

for p = 1:length(unique_pids)
    curr_pid = unique_pids{p};
    p_max = 0;
    for i = 1:n_files
        if strcmp(all_pids{i}, curr_pid)
            r_c = all_rms{i};
            % Abaikan single dropout artifact (>100 uV) saat menentukan acuan dasar
            r_valid = r_c(r_c < 100);
            if ~isempty(r_valid)
                p_max = max(p_max, max(r_valid));
            end
        end
    end
    % Pastikan nilai acuan minimal setara tegangan nominal kontraksi (minimal 10 uV)
    if p_max < 10
        p_max = 10;
    end
    patient_max(curr_pid) = p_max;
    fprintf('Acuan Kontraksi Pasien %s (RMS_max): %.2f uV\n', curr_pid, p_max);
end
fprintf('\n');

% =========================================================
% TAHAP 3: NORMALISASI, THRESHOLDING 65%, DAN PLOTTING
% =========================================================
summary_fnames   = {};
summary_pids     = {};
summary_samples  = [];
summary_windows  = [];
summary_rms_mean = [];
summary_rms_max  = [];
summary_n_kontr  = [];
summary_n_relax  = [];
summary_pct_kontr= [];
summary_pred     = {};
summary_tof_lbl  = {};
summary_tof_ratio= [];
summary_match    = {};

for i = 1:n_files
    fname   = all_fnames{i};
    pid     = all_pids{i};
    sig     = all_sig{i};
    rms_arr = all_rms{i};
    t_arr   = all_time{i};
    n_win   = length(rms_arr);
    
    % Ambil acuan RMS max pasien tersebut
    rms_ref  = patient_max(pid);
    rms_norm = rms_arr / rms_ref;
    
    % Klasifikasi per window (Threshold = 0.65)
    labels = repmat({'Relaksasi'}, n_win, 1);
    labels(rms_norm >= threshold) = {'Kontraksi'};
    
    n_kontr = sum(strcmp(labels, 'Kontraksi'));
    n_relax = n_win - n_kontr;
    pct_k   = 100 * n_kontr / n_win;
    
    % Klasifikasi akhir file (File-Level Prediction):
    % Berdasarkan prinsip klinis TOF (Train-of-Four), stimulus listrik hanya berlangsung
    % singkat (4 kedutan dalam 2 detik) di tengah perekaman kontinu 1-3 menit.
    % Adanya window kontraksi (n_kontr >= 1) mengindikasikan respons kedutan otot aktif.
    % Sedangkan jika seluruh window berada di bawah ambang batas (n_kontr == 0),
    % maka otot berada dalam kondisi lumpuh total (Deep Block / Relaksasi).
    if n_kontr >= 1
        pred_label = 'Kontraksi';
    else
        pred_label = 'Relaksasi';
    end
    
    % Ambil data Ground Truth TOFscan
    if isKey(tof_map, fname)
        gt_info   = tof_map(fname);
        tof_lbl   = gt_info.Label;
        tof_ratio = gt_info.TOF_Ratio;
    else
        tof_lbl   = 'N/A';
        tof_ratio = NaN;
    end
    
    if strcmp(pred_label, tof_lbl)
        match_str = 'Cocok';
    else
        match_str = 'Beda';
    end
    
    % Simpan CSV detail window
    T_detail = table(t_arr, rms_arr, repmat(rms_ref, n_win, 1), rms_norm, labels, ...
        'VariableNames', {'Time_s', 'RMS', 'RMS_Ref', 'RMS_Norm', 'Class'});
    writetable(T_detail, fullfile(out_data, fname));
    
    % Plot 3-Subplot
    time_sig = (0:length(sig)-1)' / Fs;
    mask_k   = strcmp(labels, 'Kontraksi');
    
    fig = figure('Visible', 'off', 'Position', [100 100 1200 800]);
    
    subplot(3, 1, 1);
    plot(time_sig, sig, 'Color', [0.27 0.51 0.71], 'LineWidth', 0.5);
    title(sprintf('Preprocessed EMG — %s (TOF: %s, %d%%)', strrep(fname,'_','\_'), tof_lbl, tof_ratio));
    xlabel('Waktu (s)'); ylabel('Amplitudo (\muV)'); grid on;
    
    subplot(3, 1, 2);
    plot(t_arr, rms_arr, '-o', 'Color', [1 0.55 0], 'LineWidth', 1, 'MarkerSize', 2);
    title(sprintf('RMS per Window (200 ms, 50%% overlap) | Mean: %.2f \\muV', mean(rms_arr)));
    xlabel('Waktu (s)'); ylabel('RMS (\muV)'); grid on;
    
    subplot(3, 1, 3);
    plot(t_arr, rms_norm, '-', 'Color', [0.6 0.6 0.6], 'LineWidth', 0.8); hold on;
    yline(threshold, '--r', sprintf('Threshold = %.2f (Acuan: %.1f \\muV)', threshold, rms_ref), 'LineWidth', 1.2);
    scatter(t_arr(mask_k),  rms_norm(mask_k),  15, 'g', 'filled', 'DisplayName', 'Kontraksi');
    scatter(t_arr(~mask_k), rms_norm(~mask_k), 10, 'r', 'filled', 'DisplayName', 'Relaksasi');
    title(sprintf('RMS Ternormalisasi & Klasifikasi: MyoWare = %s | TOFscan = %s (%s)', pred_label, tof_lbl, match_str));
    xlabel('Waktu (s)'); ylabel('RMS Norm');
    legend('Location', 'best', 'FontSize', 8); grid on;
    
    saveas(fig, fullfile(out_plots, strrep(fname, '.csv', '.png')));
    close(fig);
    
    % Simpan ke array ringkasan
    summary_fnames{end+1}   = fname;       %#ok<AGROW>
    summary_pids{end+1}     = pid;         %#ok<AGROW>
    summary_samples(end+1)  = length(sig); %#ok<AGROW>
    summary_windows(end+1)  = n_win;       %#ok<AGROW>
    summary_rms_mean(end+1) = mean(rms_arr);%#ok<AGROW>
    summary_rms_max(end+1)  = max(rms_arr);%#ok<AGROW>
    summary_n_kontr(end+1)  = n_kontr;     %#ok<AGROW>
    summary_n_relax(end+1)  = n_relax;     %#ok<AGROW>
    summary_pct_kontr(end+1)= pct_k;       %#ok<AGROW>
    summary_pred{end+1}     = pred_label;  %#ok<AGROW>
    summary_tof_lbl{end+1}  = tof_lbl;     %#ok<AGROW>
    summary_tof_ratio(end+1)= tof_ratio;   %#ok<AGROW>
    summary_match{end+1}    = match_str;   %#ok<AGROW>
    
    fprintf('  [%d/%d] %s -> MyoWare: %s | TOF: %s [%s]\n', ...
        i, n_files, fname, pred_label, tof_lbl, match_str);
end

% Simpan tabel ringkasan ke feature_summary.csv
T_sum = table(summary_fnames', summary_pids', summary_samples', summary_windows', ...
    summary_rms_mean', summary_rms_max', summary_n_kontr', summary_n_relax', ...
    summary_pct_kontr', summary_pred', summary_tof_lbl', summary_tof_ratio', summary_match', ...
    'VariableNames', {'Filename', 'Pasien', 'N_Samples', 'N_Windows', ...
                      'RMS_Mean', 'RMS_Max', 'N_Kontraksi', 'N_Relaksasi', ...
                      'Pct_Kontraksi', 'MyoWare_Class', 'TOF_Class', 'TOF_Ratio_Pct', 'Match'});

out_summary_file = fullfile(out_base, 'feature_summary.csv');
writetable(T_sum, out_summary_file);

n_match = sum(strcmp(summary_match, 'Cocok'));
fprintf('\n================== RINGKASAN HASIL ==================\n');
fprintf('Total File Diproses : %d file\n', n_files);
fprintf('Kesesuaian (Akurasi): %d / %d (%.1f%%)\n', n_match, n_files, (n_match/n_files)*100);
fprintf('Tabel ringkasan     : %s\n', out_summary_file);
fprintf('=====================================================\n');
