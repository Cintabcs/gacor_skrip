% =========================================================================
% LIMA_PERBANDINGAN_MYOWARE_TOF.M
% Perbandingan Klasifikasi Sensor MyoWare vs Standard Medis IDMed TOFscan
% Menghasilkan Uji Wilcoxon, Confusion Matrix, dan Grafik Komparasi
% =========================================================================

clear; clc; close all;
script_dir = fileparts(mfilename('fullpath'));
if isempty(script_dir)
    script_dir = pwd;
end

fprintf('Menjalankan Perbandingan MyoWare vs TOFscan...\n');
run(fullfile(script_dir, 'empat_uji_wilcoxon.m'));
