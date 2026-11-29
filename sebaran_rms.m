% =========================================================================
% SEBARAN_RMS.M
% Visualisasi Sebaran Nilai RMS per Rekaman & per Kelas Berbasis MATLAB
% Menggantikan script Python lama (2_bland_altman_sebaran_rms.py)
% Resolusi Tinggi 300 DPI
% =========================================================================

clear; clc; close all;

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

fprintf('=========================================================================\n');
fprintf('         VISUALISASI SEBARAN NILAI RMS (MURNI MATLAB 300 DPI)           \n');
fprintf('=========================================================================\n\n');
fprintf('Memuat data dari: %s\n', master_csv);

T_master = readtable(master_csv);
n_files  = height(T_master);

detail_dir = fullfile(hasil_dir, 'tabel_csv', 'detail_rms_per_window');
all_rms  = cell(n_files, 1);
thr_val  = zeros(n_files, 1);
is_tof_k = zeros(n_files, 1);
is_match = zeros(n_files, 1);
labels_x = cell(n_files, 1);

for i = 1:n_files
    fname = T_master.Filename{i};
    f_detail = fullfile(detail_dir, fname);
    if ~exist(f_detail, 'file')
        error('File detail window tidak ditemukan: %s', f_detail);
    end
    T_det = readtable(f_detail);
    all_rms{i} = T_det.RMS;
    thr_val(i) = 0.65 * T_det.RMS_Ref(1);
    
    if strcmp(T_master.Ground_Truth_TOF{i}, 'Kontraksi')
        is_tof_k(i) = 1;
    else
        is_tof_k(i) = 0;
    end
    
    if strcmp(T_master.Kesesuaian{i}, 'Cocok')
        is_match(i) = 1;
    else
        is_match(i) = 0;
    end
    
    clean_name = strrep(strrep(fname, '_HASIL.csv', ''), '_', ' ');
    labels_x{i} = clean_name;
end

% -------------------------------------------------------------------------
% 1. PLOT SEBARAN RMS PER REKAMAN
% -------------------------------------------------------------------------
fig1 = figure('Visible', 'off', 'Position', [80, 80, 1350, 680], 'Color', 'w');
ax1  = axes(fig1);
hold(ax1, 'on');

% Gabungkan data ke vektor tunggal dan grouping variable untuk boxplot
all_vals  = [];
all_grps  = [];
for i = 1:n_files
    n_w = length(all_rms{i});
    all_vals = [all_vals; all_rms{i}]; %#ok<AGROW>
    all_grps = [all_grps; repmat(i, n_w, 1)]; %#ok<AGROW>
end

boxplot(ax1, all_vals, all_grps, 'Colors', 'k', 'Symbol', '.', ...
        'OutlierSize', 7, 'Widths', 0.6, 'Labels', labels_x);

% Atur warna kotak boxplot: biru (#9ecae1) untuk Relaksasi, merah (#fc9272) untuk Kontraksi
col_relax = [0.62, 0.79, 0.88];
col_contr = [0.99, 0.57, 0.45];

h_boxes = findobj(ax1, 'Tag', 'Box');
% findobj mengembalikan objek dalam urutan terbalik
h_boxes = flipud(h_boxes);

for i = 1:n_files
    if i <= length(h_boxes)
        patch_x = get(h_boxes(i), 'XData');
        patch_y = get(h_boxes(i), 'YData');
        if is_tof_k(i) == 1
            box_col = col_contr;
        else
            box_col = col_relax;
        end
        patch(patch_x, patch_y, box_col, 'EdgeColor', [0.2 0.2 0.2], ...
              'FaceAlpha', 0.85, 'LineWidth', 1.0, 'Parent', ax1);
    end
end

% Gambar ulang garis median dan whisker agar berada di atas patch
h_medians = findobj(ax1, 'Tag', 'Median');
for k = 1:length(h_medians)
    set(h_medians(k), 'Color', [0.1 0.1 0.1], 'LineWidth', 1.8);
    uistack(h_medians(k), 'top');
end

% Gambar garis threshold ungu per rekaman
for i = 1:n_files
    plot(ax1, [i - 0.35, i + 0.35], [thr_val(i), thr_val(i)], ...
         'Color', [0.55, 0.15, 0.70], 'LineWidth', 2.0);
end

% Garis batas artefak 100 uV
yline(ax1, 100, 'Color', [0.45 0.45 0.45], 'LineStyle', ':', 'LineWidth', 1.4);
text(ax1, 20.45, 100, 'Batas artefak 100 \muV', 'FontSize', 9, ...
     'Color', [0.4 0.4 0.4], 'VerticalAlignment', 'middle');

% Tanda checkmark / cross kesesuaian di bagian bawah
for i = 1:n_files
    if is_match(i) == 1
        sym  = char(10003); % Checkmark
        col_sym = [0.10, 0.65, 0.20];
    else
        sym  = char(10007); % Cross
        col_sym = [0.85, 0.15, 0.15];
    end
    text(ax1, i, 1.60, sym, 'FontSize', 12, 'FontWeight', 'bold', ...
         'Color', col_sym, 'HorizontalAlignment', 'center');
end

set(ax1, 'YScale', 'log');
ylim(ax1, [1.3, 300]);
yticks(ax1, [2, 5, 10, 20, 50, 100, 200]);
yticklabels(ax1, {'2', '5', '10', '20', '50', '100', '200'});

xlim(ax1, [0.3, 21.6]);
xtickangle(ax1, 45);
set(ax1, 'FontSize', 9.5, 'GridAlpha', 0.25);
grid(ax1, 'on');
box(ax1, 'on');

ylabel(ax1, 'RMS per window 200 ms (\muV, skala log)', 'FontSize', 11, 'FontWeight', 'bold');
xlabel(ax1, 'Rekaman Sesi Uji Klinis (4 Pasien \times 5 Fase)', 'FontSize', 11, 'FontWeight', 'bold');

% Dummy plot untuk legend
h_rel = patch(NaN, NaN, col_relax, 'EdgeColor', 'k', 'FaceAlpha', 0.85);
h_kon = patch(NaN, NaN, col_contr, 'EdgeColor', 'k', 'FaceAlpha', 0.85);
h_thr = plot(NaN, NaN, 'Color', [0.55, 0.15, 0.70], 'LineWidth', 2.0);
h_art = plot(NaN, NaN, 'Color', [0.45, 0.45, 0.45], 'LineStyle', ':', 'LineWidth', 1.4);

legend(ax1, [h_rel, h_kon, h_thr, h_art], ...
       {'TOFscan Relaksasi (12 rekaman)', 'TOFscan Kontraksi (8 rekaman)', ...
        'Threshold Kontraksi (0,65 \times Acuan)', 'Batas Cutoff Artefak (100 \muV)'}, ...
       'Location', 'northwest', 'FontSize', 9.5);

% Simpan Gambar Sebaran RMS per Rekaman
out_png1 = fullfile(hasil_dir, 'sebaran_rms.png');
exportgraphics(fig1, out_png1, 'Resolution', 300);
copyfile(out_png1, fullfile(hasil_dir, 'sebaran_rms_per_rekaman.png'));

if exist(fullfile(hasil_dir, 'grafik'), 'dir')
    copyfile(out_png1, fullfile(hasil_dir, 'grafik', 'sebaran_rms.png'));
    copyfile(out_png1, fullfile(hasil_dir, 'grafik', 'sebaran_rms_per_rekaman.png'));
end

dl_dir = 'C:\Users\PRINCESS CINTA\Downloads';
if exist(dl_dir, 'dir')
    copyfile(out_png1, fullfile(dl_dir, 'sebaran_rms.png'));
    copyfile(out_png1, fullfile(dl_dir, 'sebaran_rms_per_rekaman.png'));
end
close(fig1);

fprintf('[OK] Grafik sebaran RMS berhasil disimpan: %s (300 DPI)\n', out_png1);

% -------------------------------------------------------------------------
% 2. PLOT SEBARAN RMS PER KELAS TOF (RELAKSASI VS KONTRAKSI)
% -------------------------------------------------------------------------
fig2 = figure('Visible', 'off', 'Position', [100, 100, 750, 600], 'Color', 'w');
ax2  = axes(fig2);
hold(ax2, 'on');

rms_group_rel = [];
rms_group_kon = [];

for i = 1:n_files
    if is_tof_k(i) == 1
        rms_group_kon = [rms_group_kon; all_rms{i}]; %#ok<AGROW>
    else
        rms_group_rel = [rms_group_rel; all_rms{i}]; %#ok<AGROW>
    end
end

all_class_vals = [rms_group_rel; rms_group_kon];
all_class_grps = [ones(length(rms_group_rel), 1); 2 * ones(length(rms_group_kon), 1)];

lbl_rel = sprintf('TOF Relaksasi\n(12 rekaman, %d window)', length(rms_group_rel));
lbl_kon = sprintf('TOF Kontraksi\n(8 rekaman, %d window)', length(rms_group_kon));

boxplot(ax2, all_class_vals, all_class_grps, 'Colors', 'k', 'Symbol', '.', ...
        'OutlierSize', 6, 'Widths', 0.5, 'Labels', {lbl_rel, lbl_kon});

h_boxes2 = findobj(ax2, 'Tag', 'Box');
h_boxes2 = flipud(h_boxes2);
patch(get(h_boxes2(1), 'XData'), get(h_boxes2(1), 'YData'), col_relax, ...
      'EdgeColor', 'k', 'FaceAlpha', 0.85, 'LineWidth', 1.2, 'Parent', ax2);
patch(get(h_boxes2(2), 'XData'), get(h_boxes2(2), 'YData'), col_contr, ...
      'EdgeColor', 'k', 'FaceAlpha', 0.85, 'LineWidth', 1.2, 'Parent', ax2);

h_medians2 = findobj(ax2, 'Tag', 'Median');
for k = 1:length(h_medians2)
    set(h_medians2(k), 'Color', [0.1 0.1 0.1], 'LineWidth', 2.0);
    uistack(h_medians2(k), 'top');
end

set(ax2, 'YScale', 'log');
ylim(ax2, [1.3, 300]);
yticks(ax2, [2, 5, 10, 20, 50, 100, 200]);
yticklabels(ax2, {'2', '5', '10', '20', '50', '100', '200'});
set(ax2, 'FontSize', 10, 'GridAlpha', 0.25);
grid(ax2, 'on');
box(ax2, 'on');

ylabel(ax2, 'RMS per window 200 ms (\muV, skala log)', 'FontSize', 11, 'FontWeight', 'bold');

% Teks Median & P95
med_rel = median(rms_group_rel);
med_kon = median(rms_group_kon);
p95_rel = prctile(rms_group_rel, 95);
p95_kon = prctile(rms_group_kon, 95);

text(ax2, 1, 2.0, sprintf('Median: %0.2f \\muV\nP95: %0.2f \\muV', med_rel, p95_rel), ...
     'HorizontalAlignment', 'center', 'FontSize', 9.5, 'FontWeight', 'bold', 'Color', [0.15 0.35 0.55]);
text(ax2, 2, 2.0, sprintf('Median: %0.2f \\muV\nP95: %0.2f \\muV', med_kon, p95_kon), ...
     'HorizontalAlignment', 'center', 'FontSize', 9.5, 'FontWeight', 'bold', 'Color', [0.75 0.25 0.15]);

out_png2 = fullfile(hasil_dir, 'sebaran_rms_per_kelas.png');
exportgraphics(fig2, out_png2, 'Resolution', 300);

if exist(fullfile(hasil_dir, 'grafik'), 'dir')
    copyfile(out_png2, fullfile(hasil_dir, 'grafik', 'sebaran_rms_per_kelas.png'));
end
if exist(dl_dir, 'dir')
    copyfile(out_png2, fullfile(dl_dir, 'sebaran_rms_per_kelas.png'));
end
close(fig2);

fprintf('[OK] Grafik sebaran RMS per kelas berhasil disimpan: %s (300 DPI)\n', out_png2);
fprintf('=========================================================================\n');
