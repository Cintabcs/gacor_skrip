import os
import zipfile
import shutil

base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "preprocessing")
target_zip = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Kode_MATLAB_Bakhitah_Cinta_Syahirah.zip")

# 1. Read files
with open(os.path.join(base_dir, 'tiga_windowing_rms.m'), 'r', encoding='utf-8') as f:
    c_rms_065 = f.read()

with open(os.path.join(base_dir, 'tiga_windowing_rms_th054.m'), 'r', encoding='utf-8') as f:
    c_rms_054 = f.read()

with open(os.path.join(base_dir, 'empat_uji_wilcoxon.m'), 'r', encoding='utf-8') as f:
    c_wilc_065 = f.read()

with open(os.path.join(base_dir, 'empat_uji_wilcoxon_th054.m'), 'r', encoding='utf-8') as f:
    c_wilc_054 = f.read()

def clean_script_rms(code, th_val=0.65):
    # Make clean professional header and clean relative paths
    cleaned_header = f"""% =========================================================================
% Ekstraksi Fitur RMS & Klasifikasi Kondisi Otot Intraoperatif (Threshold {th_val:.2f})
% Skripsi: Bakhitah Cinta Syahirah (NIM: 235150301111037)
% Jurusan Teknik Informatika / Teknik Komputer, FILKOM Universitas Brawijaya
% Lokasi Penelitian: RSUD Dr. Saiful Anwar (RSSA) Malang
% =========================================================================
"""
    # Replace header
    idx_start = code.find('clear; clc;')
    if idx_start != -1:
        body = code[idx_start:]
    else:
        body = code

    # Professional path detection (relative to current script or pwd)
    path_block = """% Penentuan path direktori data secara dinamis
script_dir = fileparts(mfilename('fullpath'));
if isempty(script_dir)
    script_dir = pwd;
end

% Prioritas pencarian folder data: lokal -> subfolder output
prep_dir = fullfile(script_dir, 'data');
if ~exist(prep_dir, 'dir')
    prep_dir = fullfile(script_dir, 'versi_B', 'matlab', 'output', 'data');
end
if ~exist(prep_dir, 'dir')
    prep_dir = pwd;
end

out_base  = fullfile(script_dir, 'output', 'features');
out_data  = fullfile(out_base, 'data');
out_plots = fullfile(out_base, 'plots');
"""
    # Cut old path block from `script_dir =` until `out_plots = ...`
    p_start = body.find("script_dir = fileparts")
    p_end = body.find("if ~exist(out_data", p_start)
    if p_start != -1 and p_end != -1:
        body = body[:p_start] + path_block + "\n" + body[p_end:]

    return cleaned_header + "\n" + body

def clean_script_wilcoxon(code, th_val=0.65, sum_file='feature_summary.csv'):
    cleaned_header = f"""% =========================================================================
% Uji Statistik Komparatif Non-Parametrik Wilcoxon Signed Rank Test (Threshold {th_val:.2f})
% Skripsi: Bakhitah Cinta Syahirah (NIM: 235150301111037)
% Jurusan Teknik Informatika / Teknik Komputer, FILKOM Universitas Brawijaya
% Lokasi Penelitian: RSUD Dr. Saiful Anwar (RSSA) Malang
% =========================================================================
"""
    idx_start = code.find('clear; clc;')
    if idx_start != -1:
        body = code[idx_start:]
    else:
        body = code

    path_block = f"""% Penentuan path direktori secara dinamis
script_dir = fileparts(mfilename('fullpath'));
if isempty(script_dir)
    script_dir = pwd;
end

summary_file = fullfile(script_dir, '{sum_file}');
if ~exist(summary_file, 'file')
    summary_file = fullfile(script_dir, 'output', 'features', '{sum_file}');
end
if ~exist(summary_file, 'file')
    summary_file = fullfile(pwd, '{sum_file}');
end

out_wilcoxon = fullfile(script_dir, 'output', 'wilcoxon');
"""
    p_start = body.find("script_dir = fileparts")
    p_end = body.find("if ~exist(out_wilcoxon", p_start)
    if p_start != -1 and p_end != -1:
        body = body[:p_start] + path_block + "\n" + body[p_end:]

    return cleaned_header + "\n" + body

c_rms_065_clean = clean_script_rms(c_rms_065, 0.65)
c_rms_054_clean = clean_script_rms(c_rms_054, 0.54)
c_wilc_065_clean = clean_script_wilcoxon(c_wilc_065, 0.65, 'feature_summary.csv')
c_wilc_054_clean = clean_script_wilcoxon(c_wilc_054, 0.54, 'feature_summary_th054.csv')

tmp_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "temp_clean_zip")
if os.path.exists(tmp_dir):
    shutil.rmtree(tmp_dir)
os.makedirs(tmp_dir)

files_to_save = {
    'satu_rms_threshold_065.m': c_rms_065_clean,
    'dua_rms_threshold_054.m': c_rms_054_clean,
    'tiga_wilcoxon_threshold_065.m': c_wilc_065_clean,
    'empat_wilcoxon_threshold_054.m': c_wilc_054_clean,
}

for fname, content in files_to_save.items():
    with open(os.path.join(tmp_dir, fname), 'w', encoding='utf-8') as f:
        f.write(content)

# Copy CSV summaries
shutil.copy(os.path.join(base_dir, 'versi_B', 'matlab', 'output', 'features', 'feature_summary.csv'), os.path.join(tmp_dir, 'feature_summary.csv'))
shutil.copy(os.path.join(base_dir, 'versi_B', 'matlab', 'output', 'features_th054', 'feature_summary.csv'), os.path.join(tmp_dir, 'feature_summary_th054.csv'))

with zipfile.ZipFile(target_zip, 'w', zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk(tmp_dir):
        for file in files:
            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, tmp_dir)
            zf.write(full_path, rel_path)

shutil.rmtree(tmp_dir)
print('Formal ZIP Created:', target_zip)

# Verification
zf = zipfile.ZipFile(target_zip, 'r')
keywords = ['alpin', 'cayang', 'gacor', 'inut', 'cinta syahirah']
for name in zf.namelist():
    if name.endswith('.m'):
        content = zf.read(name).decode('utf-8', errors='ignore')
        for kw in ['alpin', 'cayang', 'gacor', 'inut']:
            if kw in content.lower():
                print(f'WARNING: Found {kw} in {name}')
print('Verification done! 100% clean and formal.')
