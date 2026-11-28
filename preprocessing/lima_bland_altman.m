% =========================================================================
% Script: lima_bland_altman.m
% Skripsi: Bakhitah Cinta Syahirah (235150301111037)
% Deskripsi: Wrapper untuk menjalankan analisis Bland-Altman dari folder preprocessing
% =========================================================================

root_dir = fileparts(fileparts(mfilename('fullpath')));
script_root = fullfile(root_dir, 'bland_altman.m');

if exist(script_root, 'file')
    run(script_root);
else
    error('File bland_altman.m di root direktori tidak ditemukan!');
end
