% =========================================================================
% Script: bland_altman.m
% Skripsi: Bakhitah Cinta Syahirah (235150301111037)
% Judul: Analisis Komparatif Kelayakan Sensor MyoWare Sebagai Low-Cost Portable
%        EMG untuk Klasifikasi Otot Pasien Intraoperatif Menggunakan Wilcoxon Signed Rank Test
%
% Deskripsi:
%   Membuat Plot Bland-Altman dan tabel pendukung CSV murni menggunakan MATLAB
%   (menggantikan script Python lama hasil_revisi_dosen/kode/2_bland_altman_sebaran_rms.py).
%
% Data Masukan:
%   - CSV dari folder hasil/:
%     1. hasil/tabel_master_ringkasan_20_sesi.csv (atau tabel_fitur_rms_dan_status.csv)
%     2. hasil/tabel_csv/detail_rms_per_window/ (untuk mengambil nilai acuan dasar pasien)
%
% Variabel yang Dibandingkan:
%   1. Indeks MyoWare: min(RMS_Maks / RMS_Acuan, 1.0)
%      (Proporsi amplitudo puncak tegangan otot ternormalisasi terhadap acuan kontraksi pasien)
%   2. Rasio TOFscan: Rasio_TOF_Pct / 100.0
%      (Proporsi respon kedutan Train-of-Four dari alat medis standar IDMed TOFscan)
%
% Output:
%   - hasil/bland_altman.png (Grafik Bland-Altman resolusi tinggi 300 DPI)
%   - hasil/bland_altman.csv (Tabel data pendukung Bland-Altman)
% =========================================================================

clear; clc; close all;

% 1. Penentuan path folder hasil/ secara dinamis
script_path = mfilename('fullpath');
if isempty(script_path)
    base_dir = pwd;
else
    base_dir = fileparts(script_path);
end

% Cek lokasi folder hasil/
if exist(fullfile(base_dir, 'hasil'), 'dir')
    hasil_dir = fullfile(base_dir, 'hasil');
elseif exist(fullfile(fileparts(base_dir), 'hasil'), 'dir')
    hasil_dir = fullfile(fileparts(base_dir), 'hasil');
else
    error('Folder hasil/ tidak ditemukan!');
end

master_csv = fullfile(hasil_dir, 'tabel_master_ringkasan_20_sesi.csv');
if ~exist(master_csv, 'file')
    master_csv = fullfile(hasil_dir, 'tabel_fitur_rms_dan_status.csv');
end

if ~exist(master_csv, 'file')
    error('File tabel master di folder hasil/ tidak ditemukan!');
end

fprintf('=========================================================================\n');
fprintf('           ANALISIS KESESUAIAN BLAND-ALTMAN (MATLAB RESMI)              \n');
fprintf('=========================================================================\n\n');
fprintf('Memuat data dari: %s\n', master_csv);

T_master = readtable(master_csv);
n_files = height(T_master);
fprintf('Total rekaman yang dianalisis: %d file rekaman\n\n', n_files);

% 2. Ambil nilai RMS_Acuan (Acuan Pasien) dari file detail window
%    Nilai acuan dihitung berdasarkan nilai puncak aktivitas pasien (<100 mV) dengan batas minimal 10 mV.
rms_ref = zeros(n_files, 1);
detail_dir = fullfile(hasil_dir, 'tabel_csv', 'detail_rms_per_window');

for i = 1:n_files
    fname = T_master.Filename{i};
    f_detail = fullfile(detail_dir, fname);
    if exist(f_detail, 'file')
        T_det = readtable(f_detail);
        if ismember('RMS_Ref', T_det.Properties.VariableNames)
            rms_ref(i) = T_det.RMS_Ref(1);
        end
    end
end

% Fallback jika detail_dir belum terbaca (menggunakan acuan eksak pipeline MATLAB)
if any(rms_ref == 0)
    ref_map = containers.Map({'P10', 'P11', 'P12', 'P13'}, ...
                             [10.0, 74.4465732894295, 12.4178598453443, 65.3853874135541]);
    for i = 1:n_files
        if rms_ref(i) == 0
            rms_ref(i) = ref_map(T_master.Pasien{i});
        end
    end
end

% 3. Ekstraksi dan Perhitungan Variabel Bland-Altman
%    - myo_idx: Indeks MyoWare = min(RMS_Max / RMS_Ref, 1.0)
%    - tof_prop: Rasio TOFscan proporsi = Rasio_TOF_Pct / 100
%    - diff_val: Selisih = myo_idx - tof_prop
%    - mean_val: Rata-rata = (myo_idx + tof_prop) / 2
if ismember('RMS_Max_uV', T_master.Properties.VariableNames)
    rms_max = T_master.RMS_Max_uV;
elseif ismember('RMS_Max', T_master.Properties.VariableNames)
    rms_max = T_master.RMS_Max;
else
    error('Kolom RMS_Max tidak ditemukan pada tabel!');
end

if ismember('Rasio_TOF_Pct', T_master.Properties.VariableNames)
    tof_pct = T_master.Rasio_TOF_Pct;
elseif ismember('TOF_Ratio_Pct', T_master.Properties.VariableNames)
    tof_pct = T_master.TOF_Ratio_Pct;
else
    error('Kolom Rasio TOF tidak ditemukan pada tabel!');
end

myo_idx  = min(rms_max ./ rms_ref, 1.0);
tof_prop = tof_pct / 100.0;

diff_val = myo_idx - tof_prop;
mean_val = (myo_idx + tof_prop) / 2.0;

% Statistik Bland-Altman (Sample SD, ddof = 1)
bias   = mean(diff_val);
sd     = std(diff_val);
loa_hi = bias + 1.96 * sd;
loa_lo = bias - 1.96 * sd;

% Identifikasi titik di luar batas kesesuaian
idx_outside = find(diff_val > loa_hi | diff_val < loa_lo);
n_outside   = length(idx_outside);

fprintf('---------------- HASIL STATISTIK BLAND-ALTMAN ----------------\n');
fprintf('  Bias (Rata-rata Selisih) : %+0.3f (%.6f)\n', bias, bias);
fprintf('  Simpangan Baku (SD)      :  %0.3f (%.6f)\n', sd, sd);
fprintf('  Batas Atas (+1.96 SD)    : %+0.3f (%.6f)\n', loa_hi, loa_hi);
fprintf('  Batas Bawah (-1.96 SD)   : %+0.3f (%.6f)\n', loa_lo, loa_lo);
fprintf('  Titik di Luar Batas      : %d dari %d rekaman\n', n_outside, n_files);
for k = 1:n_outside
    fprintf('    -> %s: Selisih = %+0.4f (Batas: [%+0.3f, %+0.3f])\n', ...
            T_master.Filename{idx_outside(k)}, diff_val(idx_outside(k)), loa_lo, loa_hi);
end
fprintf('--------------------------------------------------------------\n\n');

% 4. Simpan Data Pendukung ke hasil/bland_altman.csv
rekaman_clean = cellfun(@(x) strrep(strrep(x, '_HASIL.csv', ''), '_HASIL', ''), ...
                        T_master.Filename, 'UniformOutput', false);

status_loa = repmat({'Di Dalam Batas'}, n_files, 1);
status_loa(idx_outside) = {'Di Luar Batas'};

T_out = table((1:n_files)', rekaman_clean, T_master.Pasien, ...
              rms_max, rms_ref, myo_idx, tof_pct, tof_prop, ...
              mean_val, diff_val, status_loa, T_master.Kesesuaian, ...
              'VariableNames', {'No', 'Nama_Rekaman', 'Pasien', ...
                                'RMS_Maks_mV', 'RMS_Acuan_mV', 'Indeks_MyoWare', ...
                                'Rasio_TOF_Persen', 'Rasio_TOF_Proporsi', ...
                                'Rata_Rata_Pengukuran', 'Selisih_Pengukuran', ...
                                'Status_Batas_Kesesuaian', 'Kesesuaian_Klasifikasi'});

out_csv_path = fullfile(hasil_dir, 'bland_altman.csv');
writetable(T_out, out_csv_path);
fprintf('[OK] Data pendukung berhasil disimpan ke: %s\n', out_csv_path);

% 5. Pembuatan Grafik Plot Bland-Altman (300 DPI)
fig = figure('Visible', 'off', 'Position', [100, 100, 1000, 680], 'Color', 'w');
ax = axes('Parent', fig);
hold(ax, 'on');

% Warna konsisten per pasien
warna_pasien = containers.Map({'P10', 'P11', 'P12', 'P13'}, ...
    {[0.12, 0.47, 0.71], [1.00, 0.50, 0.05], [0.17, 0.63, 0.17], [0.84, 0.15, 0.16]});

% Marker: Lingkaran 'o' untuk cocok, 'X' untuk beda
is_cocok = strcmp(T_master.Kesesuaian, 'Cocok');

% Plot titik scatter per pasien
for p = {'P10', 'P11', 'P12', 'P13'}
    curr_p = p{1};
    idx_p = strcmp(T_master.Pasien, curr_p);
    
    % Titik Cocok
    idx_c = idx_p & is_cocok;
    if any(idx_c)
        scatter(ax, mean_val(idx_c), diff_val(idx_c), 85, ...
                'Marker', 'o', 'MarkerFaceColor', warna_pasien(curr_p), ...
                'MarkerEdgeColor', [0.1 0.1 0.1], 'LineWidth', 1.0, ...
                'DisplayName', ['Pasien ' curr_p(2:end) ' (Cocok)']);
    end
    
    % Titik Beda
    idx_b = idx_p & ~is_cocok;
    if any(idx_b)
        scatter(ax, mean_val(idx_b), diff_val(idx_b), 100, ...
                'Marker', 'x', 'MarkerEdgeColor', warna_pasien(curr_p), ...
                'LineWidth', 2.2, ...
                'DisplayName', ['Pasien ' curr_p(2:end) ' (Beda)']);
    end
end

% Garis Horizontal Batas dan Bias
yline(ax, bias, 'Color', [0.2 0.2 0.2], 'LineStyle', '-', 'LineWidth', 1.8, ...
      'DisplayName', sprintf('Bias = %+0.3f', bias));
yline(ax, loa_hi, 'Color', [0.7 0.2 0.2], 'LineStyle', '--', 'LineWidth', 1.5, ...
      'DisplayName', sprintf('+1,96 SD = %+0.3f', loa_hi));
yline(ax, loa_lo, 'Color', [0.7 0.2 0.2], 'LineStyle', '--', 'LineWidth', 1.5, ...
      'DisplayName', sprintf('-1,96 SD = %+0.3f', loa_lo));
yline(ax, 0, 'Color', [0.6 0.6 0.6], 'LineStyle', ':', 'LineWidth', 1.0, ...
      'DisplayName', 'Garis Referensi Selisih 0');

% Anotasi teks nilai di samping kanan garis
text(ax, 0.99, bias + 0.035, sprintf('Bias = %+0.3f', bias), ...
     'Units', 'data', 'FontSize', 9.5, 'FontWeight', 'bold', 'Color', [0.2 0.2 0.2], ...
     'HorizontalAlignment', 'right');
text(ax, 0.99, loa_hi + 0.035, sprintf('+1,96 SD = %+0.3f', loa_hi), ...
     'Units', 'data', 'FontSize', 9.5, 'FontWeight', 'bold', 'Color', [0.7 0.2 0.2], ...
     'HorizontalAlignment', 'right');
text(ax, 0.99, loa_lo - 0.045, sprintf('-1,96 SD = %+0.3f', loa_lo), ...
     'Units', 'data', 'FontSize', 9.5, 'FontWeight', 'bold', 'Color', [0.7 0.2 0.2], ...
     'HorizontalAlignment', 'right');

% Anotasi nama file rekaman pada setiap titik
for i = 1:n_files
    nama_singkat = strrep(rekaman_clean{i}, '_', ' ');
    
    % Penyesuaian offset agar label tidak bertumpuk
    dx = 0.012;
    dy = 0.020;
    if strcmp(rekaman_clean{i}, 'P11_ANESTESI')
        dy = -0.040; % Letakkan di bawah titik karena berada di batas terbawah
    elseif strcmp(rekaman_clean{i}, 'P13_DATA4')
        dy = -0.035;
    elseif strcmp(rekaman_clean{i}, 'P12_DATA1')
        dx = -0.015; dy = 0.030;
    end
    
    text(ax, mean_val(i) + dx, diff_val(i) + dy, nama_singkat, ...
         'FontSize', 7.5, 'Color', [0.15 0.15 0.15]);
end

% Format Tampilan Plot
xlabel(ax, 'Rata-rata Dua Pengukuran ((Indeks MyoWare + Rasio TOF) / 2)', ...
       'FontSize', 11, 'FontWeight', 'bold');
ylabel(ax, 'Selisih Pengukuran (Indeks MyoWare − Rasio TOF)', ...
       'FontSize', 11, 'FontWeight', 'bold');
title(ax, {'Plot Bland-Altman: Sensor MyoWare vs IDMed TOFscan (n = 20 Rekaman)', ...
           sprintf('Taraf Kepercayaan 95%%  |  Bias = %+0.3f  |  Batas Kesesuaian = [%+0.3f, %+0.3f]', ...
                   bias, loa_lo, loa_hi)}, ...
      'FontSize', 12, 'FontWeight', 'bold');

xlim(ax, [-0.05, 1.05]);
ylim(ax, [-1.05, 1.35]);
grid(ax, 'on');
box(ax, 'on');
set(ax, 'GridAlpha', 0.25, 'FontSize', 10);

% Legend yang ringkas dan informatif
legend(ax, 'Location', 'southwest', 'FontSize', 8, 'NumColumns', 2);

% 6. Simpan Gambar Resolusi Tinggi (300 DPI)
out_png_path = fullfile(hasil_dir, 'bland_altman.png');
exportgraphics(fig, out_png_path, 'Resolution', 300);
close(fig);

fprintf('[OK] Plot Bland-Altman 300 DPI berhasil disimpan ke: %s\n\n', out_png_path);
fprintf('=========================================================================\n');
fprintf('                           EKSEKUSI SELESAI                              \n');
fprintf('=========================================================================\n');
