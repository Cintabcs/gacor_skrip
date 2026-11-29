% =========================================================================
% Script: bland_altman.m
% Skripsi: Bakhitah Cinta Syahirah (235150301111037)
% Judul: Analisis Komparatif Kelayakan Sensor MyoWare Sebagai Low-Cost Portable
%        EMG untuk Klasifikasi Otot Pasien Intraoperatif Menggunakan Wilcoxon Signed Rank Test
%
% Deskripsi:
%   Membuat Plot Bland-Altman dan tabel pendukung CSV murni menggunakan MATLAB.
%   Sesuai instruksi revisi:
%   1. Tanpa judul di dalam gambar (caption disediakan di dokumen).
%   2. Label nama titik hanya untuk P11_ANESTESI dan rekaman dengan hasil klasifikasi beda.
%   3. Format angka pada sumbu, label batas, dan legend menggunakan koma desimal (mis. 0,357, −0,491, 1,205).
%   4. Label sumbu diberi penanda "(tanpa satuan)".
%   5. Resolusi gambar 300 DPI.
%
% Data Masukan:
%   - hasil/tabel_master_ringkasan_20_sesi.csv (atau tabel_fitur_rms_dan_status.csv)
%   - hasil/tabel_csv/detail_rms_per_window/ (untuk nilai acuan pasien)
%
% Output:
%   - hasil/bland_altman.png (dan hasil/grafik/bland_altman.png)
%   - hasil/bland_altman.csv (dan hasil/tabel_csv/bland_altman.csv)
% =========================================================================

clear; clc; close all;

% 1. Penentuan path folder hasil/ secara dinamis
script_path = mfilename('fullpath');
if isempty(script_path)
    base_dir = pwd;
else
    base_dir = fileparts(script_path);
end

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
fprintf('           ANALISIS KESESUAIAN BLAND-ALTMAN (MATLAB REVISI)             \n');
fprintf('=========================================================================\n\n');
fprintf('Memuat data dari: %s\n', master_csv);

T_master = readtable(master_csv);
n_files = height(T_master);
fprintf('Total rekaman yang dianalisis: %d file rekaman\n\n', n_files);

% 2. Ambil nilai RMS_Acuan (Acuan Pasien)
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

if any(rms_ref == 0)
    ref_map = containers.Map({'P10', 'P11', 'P12', 'P13'}, ...
                             [10.0, 74.4465732894295, 12.4178598453443, 65.3853874135541]);
    for i = 1:n_files
        if rms_ref(i) == 0
            rms_ref(i) = ref_map(T_master.Pasien{i});
        end
    end
end

% 3. Ekstraksi Variabel & Perhitungan Statistik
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

idx_outside = find(diff_val > loa_hi | diff_val < loa_lo);
n_outside   = length(idx_outside);

fprintf('---------------- HASIL STATISTIK BLAND-ALTMAN ----------------\n');
fprintf('  Bias (Rata-rata Selisih) : %+0.3f (koma desimal: 0,357)\n', bias);
fprintf('  Simpangan Baku (SD)      :  %0.3f (koma desimal: 0,433)\n', sd);
fprintf('  Batas Atas (+1.96 SD)    : %+0.3f (koma desimal: 1,205)\n', loa_hi);
fprintf('  Batas Bawah (-1.96 SD)   : %+0.3f (koma desimal: −0,491)\n', loa_lo);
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
if exist(fullfile(hasil_dir, 'tabel_csv'), 'dir')
    writetable(T_out, fullfile(hasil_dir, 'tabel_csv', 'bland_altman.csv'));
end
fprintf('[OK] Data pendukung berhasil disimpan ke: %s\n', out_csv_path);

% 5. Pembuatan Plot Bland-Altman (300 DPI)
fig = figure('Visible', 'off', 'Position', [100, 100, 950, 620], 'Color', 'w');
ax = axes('Parent', fig);
hold(ax, 'on');

% Warna konsisten per pasien
warna_pasien = containers.Map({'P10', 'P11', 'P12', 'P13'}, ...
    {[0.12, 0.47, 0.71], [1.00, 0.50, 0.05], [0.17, 0.63, 0.17], [0.84, 0.15, 0.16]});

is_cocok = strcmp(T_master.Kesesuaian, 'Cocok');

% Plot titik scatter per pasien
for p = {'P10', 'P11', 'P12', 'P13'}
    curr_p = p{1};
    idx_p = strcmp(T_master.Pasien, curr_p);
    
    % Titik Cocok (lingkaran)
    idx_c = idx_p & is_cocok;
    if any(idx_c)
        scatter(ax, mean_val(idx_c), diff_val(idx_c), 85, ...
                'Marker', 'o', 'MarkerFaceColor', warna_pasien(curr_p), ...
                'MarkerEdgeColor', [0.1 0.1 0.1], 'LineWidth', 1.0, ...
                'DisplayName', ['Pasien ' curr_p(2:end) ' (Cocok)']);
    end
    
    % Titik Beda (tanda X tebal)
    idx_b = idx_p & ~is_cocok;
    if any(idx_b)
        scatter(ax, mean_val(idx_b), diff_val(idx_b), 110, ...
                'Marker', 'x', 'MarkerEdgeColor', warna_pasien(curr_p), ...
                'LineWidth', 2.4, ...
                'DisplayName', ['Pasien ' curr_p(2:end) ' (Beda)']);
    end
end

% Format teks batas dan bias dengan koma desimal dinamis
str_bias   = sprintf('Bias = %+0.3f', bias);
str_bias   = strrep(str_bias, '.', ',');
str_loa_hi = sprintf('+1,96 SD = %+0.3f', loa_hi);
str_loa_hi = strrep(str_loa_hi, '.', ',');
if loa_lo < 0
    str_loa_lo = sprintf('−1,96 SD = −%0.3f', abs(loa_lo));
else
    str_loa_lo = sprintf('−1,96 SD = %+0.3f', loa_lo);
end
str_loa_lo = strrep(str_loa_lo, '.', ',');

% Garis Horizontal Batas dan Bias (menggunakan koma desimal pada legend)
yline(ax, bias, 'Color', [0.2 0.2 0.2], 'LineStyle', '-', 'LineWidth', 1.8, ...
      'DisplayName', str_bias);
yline(ax, loa_hi, 'Color', [0.7 0.2 0.2], 'LineStyle', '--', 'LineWidth', 1.5, ...
      'DisplayName', str_loa_hi);
yline(ax, loa_lo, 'Color', [0.7 0.2 0.2], 'LineStyle', '--', 'LineWidth', 1.5, ...
      'DisplayName', str_loa_lo);
yline(ax, 0, 'Color', [0.6 0.6 0.6], 'LineStyle', ':', 'LineWidth', 1.0, ...
      'DisplayName', 'Garis Referensi Selisih 0,0');

% Anotasi teks nilai di sebelah kanan garis batas
text(ax, 0.99, bias + 0.040, str_bias, ...
     'Units', 'data', 'FontSize', 9.5, 'FontWeight', 'bold', 'Color', [0.2 0.2 0.2], ...
     'HorizontalAlignment', 'right');
text(ax, 0.99, loa_hi + 0.040, str_loa_hi, ...
     'Units', 'data', 'FontSize', 9.5, 'FontWeight', 'bold', 'Color', [0.7 0.2 0.2], ...
     'HorizontalAlignment', 'right');
text(ax, 0.99, loa_lo - 0.050, str_loa_lo, ...
     'Units', 'data', 'FontSize', 9.5, 'FontWeight', 'bold', 'Color', [0.7 0.2 0.2], ...
     'HorizontalAlignment', 'right');

% Anotasi nama titik HANYA untuk P11_ANESTESI dan titik yang klasifikasinya Beda
% Diletakkan terpisah agar tidak saling bertumpuk
for i = 1:n_files
    fname_clean = rekaman_clean{i};
    if strcmp(T_master.Kesesuaian{i}, 'Beda') || strcmp(fname_clean, 'P11_ANESTESI')
        nama_label = strrep(fname_clean, '_', ' ');
        
        switch fname_clean
            case 'P11_ANESTESI'
                % Titik outlier paling bawah (-0.8502, 0.5249)
                text(ax, mean_val(i) + 0.015, diff_val(i) - 0.045, nama_label, ...
                     'FontSize', 8.5, 'FontWeight', 'bold', 'Color', [0.84 0.15 0.16], ...
                     'HorizontalAlignment', 'left');
            case 'P11_DATA3'
                % Titik (0.5000, 1.0000) -> Geser ke KIRI ATAS
                text(ax, mean_val(i) - 0.015, diff_val(i) + 0.040, nama_label, ...
                     'FontSize', 8.5, 'FontWeight', 'bold', 'Color', [0.15 0.15 0.15], ...
                     'HorizontalAlignment', 'right');
            case 'P13_DATA4'
                % Titik (0.5000, 1.0000) -> Geser ke KANAN BAWAH
                text(ax, mean_val(i) + 0.015, diff_val(i) - 0.040, nama_label, ...
                     'FontSize', 8.5, 'FontWeight', 'bold', 'Color', [0.15 0.15 0.15], ...
                     'HorizontalAlignment', 'left');
            case 'P12_DATA4'
                % Titik (0.4501, 0.1602) -> Geser ke KIRI ATAS
                text(ax, mean_val(i) - 0.015, diff_val(i) + 0.038, nama_label, ...
                     'FontSize', 8.5, 'FontWeight', 'bold', 'Color', [0.15 0.15 0.15], ...
                     'HorizontalAlignment', 'right');
            case 'P13_DATA2'
                % Titik (0.2219, -0.2762) -> Geser ke KANAN ATAS
                text(ax, mean_val(i) + 0.015, diff_val(i) + 0.038, nama_label, ...
                     'FontSize', 8.5, 'FontWeight', 'bold', 'Color', [0.15 0.15 0.15], ...
                     'HorizontalAlignment', 'left');
            otherwise
                text(ax, mean_val(i) + 0.015, diff_val(i) + 0.035, nama_label, ...
                     'FontSize', 8.5, 'FontWeight', 'bold', 'Color', [0.15 0.15 0.15], ...
                     'HorizontalAlignment', 'left');
        end
    end
end

% Label sumbu dengan "(tanpa satuan)"
xlabel(ax, 'Rata-rata Dua Pengukuran ((Indeks MyoWare + Rasio TOF) / 2) (tanpa satuan)', ...
       'FontSize', 11, 'FontWeight', 'bold');
ylabel(ax, 'Selisih Pengukuran (Indeks MyoWare − Rasio TOF) (tanpa satuan)', ...
       'FontSize', 11, 'FontWeight', 'bold');

% Batas sumbu & format angka berkoma desimal
xlim(ax, [-0.05, 1.05]);
ylim(ax, [-1.05, 1.35]);
xticks(ax, 0:0.2:1.0);
xticklabels(ax, {'0,0', '0,2', '0,4', '0,6', '0,8', '1,0'});
yticks(ax, -1.0:0.5:1.5);
yticklabels(ax, {'−1,0', '−0,5', '0,0', '0,5', '1,0', '1,5'});

grid(ax, 'on');
box(ax, 'on');
set(ax, 'GridAlpha', 0.25, 'FontSize', 10);

% Legend berbahasa Indonesia dengan koma desimal
legend(ax, 'Location', 'southwest', 'FontSize', 8.5, 'NumColumns', 2);

% Judul di dalam gambar DIHAPUS (sesuai instruksi)

% 6. Simpan Gambar Resolusi Tinggi (300 DPI)
out_png_path = fullfile(hasil_dir, 'bland_altman.png');
exportgraphics(fig, out_png_path, 'Resolution', 300);

if exist(fullfile(hasil_dir, 'grafik'), 'dir')
    copyfile(out_png_path, fullfile(hasil_dir, 'grafik', 'bland_altman.png'));
end
dl_dir = 'C:\Users\PRINCESS CINTA\Downloads';
if exist(dl_dir, 'dir')
    copyfile(out_png_path, fullfile(dl_dir, 'bland_altman.png'));
    copyfile(fullfile(hasil_dir, 'bland_altman.csv'), fullfile(dl_dir, 'bland_altman.csv'));
end
close(fig);

fprintf('[OK] Plot Bland-Altman 300 DPI berhasil disimpan ke: %s\n\n', out_png_path);
fprintf('=========================================================================\n');
fprintf('                           EKSEKUSI SELESAI                              \n');
fprintf('=========================================================================\n');
