# Create a staging folder and copy only the report/model/theme folders you need
$staging = ".\pbip_build"
Remove-Item -Recurse -Force $staging -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Path $staging | Out-Null

# Copy required top-level report/model folders into staging
Copy-Item -Path ".\main.Report" -Destination $staging -Recurse -Force
Copy-Item -Path ".\main.SemanticModel" -Destination $staging -Recurse -Force
# If you have StaticResources or other folders required, copy them too:
Copy-Item -Path ".\main.Report\StaticResources" -Destination (Join-Path $staging "main.Report\StaticResources") -Recurse -Force -ErrorAction SilentlyContinue

# Create the PBIP (zip of the staging contents)
$dest = ".\main_updated.pbip"
if (Test-Path $dest) { Remove-Item $dest -Force }
Compress-Archive -Path (Join-Path $staging "*") -DestinationPath $dest -Force

# Cleanup staging if desired
# Remove-Item -Recurse -Force $staging