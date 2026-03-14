param(
    [string]$EnvName = "bytedance-cv-week1",
    [switch]$InstallInsightFace
)

$ErrorActionPreference = "Stop"

Write-Host "Installing OpenMMLab stack into conda env: $EnvName"

# Keep tooling fresh to reduce wheel/build issues on Windows.
conda run -n $EnvName python -m pip install --upgrade pip setuptools wheel
conda run -n $EnvName python -m pip install --upgrade openmim

# Install core OpenMMLab packages.
conda run -n $EnvName python -m mim install mmengine
conda run -n $EnvName python -m mim install mmcv
conda run -n $EnvName python -m pip install --upgrade mmdet

if ($InstallInsightFace) {
    Write-Host "Trying optional InsightFace install (wheel-only)."
    conda run -n $EnvName python -m pip install --upgrade --only-binary=:all: insightface
    if ($LASTEXITCODE -ne 0) {
        Write-Warning "InsightFace wheel is not available for this Windows/Python combo."
        Write-Warning "You can skip it for Week 1, or install Microsoft C++ Build Tools and retry from source."
    }
} else {
    Write-Host "Skipping optional InsightFace install. Use -InstallInsightFace to attempt it later."
}

Write-Host "OpenMMLab installation completed."
