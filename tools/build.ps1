param(
 [string]$Blender = 'E:\Blender 3.0\blender.exe',
 [string]$Python = 'python'
)
$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $projectRoot
function Invoke-CheckedBlender([string[]]$BlenderArgs, [string]$LogPath) {
 & $Blender @BlenderArgs *> $LogPath
 if ($LASTEXITCODE -ne 0 -or (Select-String -LiteralPath $LogPath -Pattern 'Traceback \(most recent call last\)' -Quiet)) { throw "Blender failed; see $LogPath" }
}
& $Python tools/draw_c919_wordmark.py
if ($LASTEXITCODE -ne 0) { throw 'Wordmark drawing failed' }
# Export actual door boundaries before painting the livery outlines.
Invoke-CheckedBlender -BlenderArgs @('-b','-t','8','--python','tools/build_c919.py','--','cea164','--geometry-only') -LogPath 'previews/door_layout_export.log'
& $Python tools/make_textures_v3.py
if ($LASTEXITCODE -ne 0) { throw 'Texture generation failed' }
foreach ($cabinSpec in @('cea164','cca158','csn164','test')) {
 Invoke-CheckedBlender -BlenderArgs @('-b','-t','8','--python','tools/build_c919.py','--',$cabinSpec) -LogPath "previews/build_$cabinSpec.log"
 Invoke-CheckedBlender -BlenderArgs @('-b','-t','8','--python','tools/finalize_sources.py','--',$cabinSpec) -LogPath "previews/finalize_$cabinSpec.log"
 $sceneAsset = if ($cabinSpec -eq 'cea164') {'source/C919.blend'} else {"source/C919_$cabinSpec.blend"}
 Invoke-CheckedBlender -BlenderArgs @('-b',$sceneAsset,'-t','8','--python','tools/check_geometry.py') -LogPath "previews/check_$cabinSpec.log"
 Invoke-CheckedBlender -BlenderArgs @('-b',$sceneAsset,'-t','8','--python','tools/check_entry_clearance.py') -LogPath "previews/entry_check_$cabinSpec.log"
}
Invoke-CheckedBlender -BlenderArgs @('-b','-t','8','--python','tools/check_floor_closure.py') -LogPath 'previews/floor_closure.log'
Invoke-CheckedBlender -BlenderArgs @('-b','source/C919.blend','-t','8','--python','tools/check_visibility.py') -LogPath 'previews/visibility_check.log'
Invoke-CheckedBlender -BlenderArgs @('-b','source/C919.blend','-t','8','--python','tools/check_wing_attachments.py') -LogPath 'previews/wing_check.log'
& $Python tools/package_v3.py
if ($LASTEXITCODE -ne 0) { throw 'Configuration generation failed' }
& $Python tools/validate_pack.py
if ($LASTEXITCODE -ne 0) { throw 'Validation failed' }
& $Python tools/check_boarding.py
if ($LASTEXITCODE -ne 0) { throw 'Boarding validation failed' }
foreach ($cabinSpec in @('cea164','cca158','csn164','test')) {
 $sceneAsset = if ($cabinSpec -eq 'cea164') {'source/C919.blend'} else {"source/C919_$cabinSpec.blend"}
 Invoke-CheckedBlender -BlenderArgs @('-b',$sceneAsset,'-t','8','--python','tools/check_door_window.py') -LogPath "previews/door_window_check_$cabinSpec.log"
 Invoke-CheckedBlender -BlenderArgs @('-b',$sceneAsset,'-t','8','--python','tools/check_shell_thickness.py') -LogPath "previews/shell_thickness_$cabinSpec.log"
}
& $Python tools/check_wing_markings_obj.py
if ($LASTEXITCODE -ne 0) { throw 'Exported wing lettering validation failed' }
Invoke-CheckedBlender -BlenderArgs @('-b','source/C919.blend','-t','8','--python','tools/check_airframe_coordinates.py') -LogPath 'previews/airframe_coordinate_check.log'
Invoke-CheckedBlender -BlenderArgs @('-b','source/C919.blend','-t','8','--python','tools/render_wing_obj_review.py') -LogPath 'previews/wing_obj_review.log'
& $Python tools/check_glass_config.py
if ($LASTEXITCODE -ne 0) { throw 'Native glass audit failed' }
Invoke-CheckedBlender -BlenderArgs @('-b','source/C919.blend','-t','8','--python','tools/inspect_windows.py') -LogPath 'previews/window_inspection.log'
& $Python tools/make_release.py
if ($LASTEXITCODE -ne 0) { throw 'Archive generation failed' }
Write-Output 'Build complete. In-game acceptance is still required.'
