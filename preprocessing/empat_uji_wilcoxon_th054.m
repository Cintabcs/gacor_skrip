% =========================================================================
% TAHAP 7: Uji Statistik Wilcoxon Signed Rank Test (Versi Threshold 0.54)
% Skripsi: Bakhitah Cinta Syahirah (235150301111037)
% Analisis Komparatif Kelayakan Sensor MyoWare vs IDMed TOFscan
% =========================================================================

clear; clc; close all;

script_dir = fileparts(mfilename('fullpath'));
if isempty(script_dir)
    script_dir = 'D:\FILE SKRIPSI CINTA\inut\gacor_skrip\preprocessing';
end

summary_file = fullfile(script_dir, 'versi_B', 'matlab', 'output', 'features_th054', 'feature_summary.csv');
out_wilcoxon = fullfile(script_dir, 'versi_B', 'matlab', 'output', 'wilcoxon_th054');

if ~exist(out_wilcoxon, 'dir'); mkdir(out_wilcoxon); end

if ~exist(summary_file, 'file')
    error('File %s tidak ditemukan! Jalankan tiga_windowing_rms_th054.m terlebih dahulu.', summary_file);
end

fprintf('=========================================================================\n');
fprintf('     UJI STATISTIK WILCOXON SIGNED RANK TEST (VERSI THRESHOLD 0.54)      \n');
fprintf('=========================================================================\n\n');

T = readtable(summary_file);
n_files = height(T);

myo_class = T.MyoWare_Class;
tof_class = T.TOF_Class;

myo_bin = zeros(n_files, 1);
tof_bin = zeros(n_files, 1);

for i = 1:n_files
    if strcmpi(strtrim(myo_class{i}), 'Kontraksi')
        myo_bin(i) = 1;
    end
    if strcmpi(strtrim(tof_class{i}), 'Kontraksi')
        tof_bin(i) = 1;
    end
end

TP = sum((myo_bin == 1) & (tof_bin == 1));
TN = sum((myo_bin == 0) & (tof_bin == 0));
FP = sum((myo_bin == 1) & (tof_bin == 0));
FN = sum((myo_bin == 0) & (tof_bin == 1));

accuracy    = (TP + TN) / n_files;
if (TP + FN) > 0; sensitivity = TP / (TP + FN); else; sensitivity = 0; end
if (TN + FP) > 0; specificity = TN / (TN + FP); else; specificity = 0; end
if (TP + FP) > 0; precision = TP / (TP + FP); else; precision = 0; end
if (precision + sensitivity) > 0
    f1_score = 2 * (precision * sensitivity) / (precision + sensitivity);
else
    f1_score = 0;
end

fprintf('--------------- HASIL CONFUSION MATRIX (TH = 0.54) ---------------\n');
fprintf('  True Positive  (TP) : %2d\n', TP);
fprintf('  True Negative  (TN) : %2d\n', TN);
fprintf('  False Positive (FP) : %2d\n', FP);
fprintf('  False Negative (FN) : %2d\n', FN);
fprintf('------------------------------------------------------------------\n');
fprintf('  Akurasi (Accuracy)  : %5.2f%%\n', accuracy * 100);
fprintf('  Sensitivitas        : %5.2f%%\n', sensitivity * 100);
fprintf('  Spesifisitas        : %5.2f%%\n', specificity * 100);
fprintf('  Presisi             : %5.2f%%\n', precision * 100);
fprintf('  F1-Score            : %5.2f%%\n', f1_score * 100);
fprintf('------------------------------------------------------------------\n\n');

alpha = 0.05;

try
    [p_val, h_val, stats] = signrank(myo_bin, tof_bin, 'alpha', alpha);
    if isfield(stats, 'zval'); z_stat = stats.zval; else; z_stat = NaN; end
    if isfield(stats, 'signedrank'); w_stat = stats.signedrank; else; w_stat = NaN; end
catch
    diff_bin = myo_bin - tof_bin;
    non_zero = diff_bin(diff_bin ~= 0);
    n_diff = length(non_zero);
    ranks = 1:n_diff;
    pos_sum = sum(ranks(non_zero > 0));
    neg_sum = sum(ranks(non_zero < 0));
    w_stat = min(pos_sum, neg_sum);
    mean_w = n_diff * (n_diff + 1) / 4;
    std_w  = sqrt(n_diff * (n_diff + 1) * (2 * n_diff + 1) / 24);
    z_stat = (w_stat - mean_w) / std_w;
    p_val  = 2 * (1 - normcdf(abs(z_stat)));
    h_val  = p_val <= alpha;
end

fprintf('----------- HASIL UJI WILCOXON SIGNED RANK (TH = 0.54) -----------\n');
fprintf('  Taraf Signifikansi (alpha) : %.2f\n', alpha);
fprintf('  Wilcoxon Statistic (W)     : %.2f\n', w_stat);
if ~isnan(z_stat)
    fprintf('  Z-Score Approximation      : %.4f\n', z_stat);
end
fprintf('  p-value                    : %.4f\n', p_val);
fprintf('------------------------------------------------------------------\n');

if p_val > alpha
    kesimpulan = 'H0 DITERIMA: Tidak ada perbedaan signifikan antara MyoWare dan TOFscan.';
    kelayakan  = 'SENSOR MYOWARE TERBUKTI LAYAK (FEASIBLE) SEBAGAI ALTERNATIF PORTABLE EMG!';
else
    kesimpulan = 'H0 DITOLAK: Terdapat perbedaan signifikan antara MyoWare dan TOFscan.';
    kelayakan  = 'Sensor MyoWare membutuhkan kalibrasi lanjutan (spesifisitas rendah).';
end

fprintf('  Keputusan Uji              : %s\n', kesimpulan);
fprintf('  Status Kelayakan Medis     : %s\n', kelayakan);
fprintf('------------------------------------------------------------------\n\n');

T.MyoWare_Bin = myo_bin;
T.TOF_Bin     = tof_bin;
T.Selisih     = myo_bin - tof_bin;

out_detail_csv = fullfile(out_wilcoxon, 'tabel_komparasi_wilcoxon.csv');
writetable(T, out_detail_csv);

txt_report = fullfile(out_wilcoxon, 'laporan_uji_wilcoxon.txt');
fid = fopen(txt_report, 'w');
fprintf(fid, '=========================================================================\n');
fprintf(fid, '     LAPORAN RESMI UJI WILCOXON SIGNED RANK TEST (THRESHOLD 0.54)        \n');
fprintf(fid, '     Skripsi: Bakhitah Cinta Syahirah (NIM: 235150301111037)             \n');
fprintf(fid, '=========================================================================\n\n');
fprintf(fid, '1. METRIK EVALUASI KLASIFIKASI (CONFUSION MATRIX - THRESHOLD 0.54):\n');
fprintf(fid, '   - Total Sampel Uji : %d file (4 Pasien, 5 Fase)\n', n_files);
fprintf(fid, '   - True Positive    : %d file\n', TP);
fprintf(fid, '   - True Negative    : %d file\n', TN);
fprintf(fid, '   - False Positive   : %d file\n', FP);
fprintf(fid, '   - False Negative   : %d file\n', FN);
fprintf(fid, '   - Akurasi          : %.2f%%\n', accuracy * 100);
fprintf(fid, '   - Sensitivitas     : %.2f%%\n', sensitivity * 100);
fprintf(fid, '   - Spesifisitas     : %.2f%%\n', specificity * 100);
fprintf(fid, '   - Presisi          : %.2f%%\n', precision * 100);
fprintf(fid, '   - F1-Score         : %.2f%%\n\n', f1_score * 100);

fprintf(fid, '2. PARAMETER UJI HIPOTESIS WILCOXON:\n');
fprintf(fid, '   - Taraf Signifikansi   : alpha = %.2f\n', alpha);
fprintf(fid, '   - Wilcoxon Statistic W : %.2f\n', w_stat);
fprintf(fid, '   - Z-Score Approximasi  : %.4f\n', z_stat);
fprintf(fid, '   - p-value              : %.4f\n\n', p_val);

fprintf(fid, '3. KESIMPULAN AKADEMIK & MEDIS:\n');
fprintf(fid, '   - Keputusan Uji : %s\n', kesimpulan);
fprintf(fid, '   - Evaluasi      : Pada threshold 0.54, ambang batas menjadi lebih sensitif,\n');
fprintf(fid, '                     namun rentan mendeteksi noise lantai sebagai kontraksi (False Positive naik).\n');
fclose(fid);

% Grafik 1: Confusion Matrix
fig1 = figure('Visible', 'off', 'Position', [100 100 700 550]);
cm_data = [TP, FP; FN, TN];
confusion_chart = heatmap({'Kontraksi', 'Relaksasi'}, {'Kontraksi', 'Relaksasi'}, cm_data, ...
    'Colormap', summer, 'ColorbarVisible', 'on');
confusion_chart.Title = sprintf('Confusion Matrix Threshold 0.54 (Akurasi: %.1f%%)', accuracy*100);
confusion_chart.XLabel = 'Prediksi Sensor MyoWare';
confusion_chart.YLabel = 'Ground Truth IDMed TOFscan';
confusion_chart.FontSize = 11;
saveas(fig1, fullfile(out_wilcoxon, 'confusion_matrix.png'));
close(fig1);

% Grafik 2: Bar Chart
fig2 = figure('Visible', 'off', 'Position', [100 100 1100 500]);
x_idx = 1:n_files;
b = bar(x_idx, [tof_bin, myo_bin], 0.8);
b(1).FaceColor = [0.2 0.4 0.8];
b(2).FaceColor = [0.85 0.35 0.1];
grid on;
xticks(x_idx);
xticklabels(cellfun(@(x) strrep(strrep(x,'_HASIL.csv',''),'_',' '), T.Filename, 'UniformOutput', false));
xtickangle(45);
yticks([0 1]);
yticklabels({'Relaksasi (0)', 'Kontraksi (1)'});
ylabel('Klasifikasi Kondisi Otot');
title(sprintf('Komparasi MyoWare vs TOFscan (Threshold = 0.54 | Wilcoxon p = %.4f, Akurasi = %.1f%%)', p_val, accuracy*100), 'FontSize', 12);
legend({'IDMed TOFscan (Ground Truth)', 'MyoWare Sensor (Prediksi)'}, 'Location', 'northeast', 'FontSize', 10);
saveas(fig2, fullfile(out_wilcoxon, 'grafik_komparasi_klasifikasi.png'));
close(fig2);

fprintf('Output Threshold 0.54 berhasil disimpan di:\n%s\n', out_wilcoxon);
fprintf('=========================================================================\n');
