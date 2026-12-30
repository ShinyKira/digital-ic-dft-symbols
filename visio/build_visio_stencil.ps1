<#
.SYNOPSIS
  Build a 100% Microsoft Visio-native .vssx stencil from the 75 IEEE IC/DFT SVGs
  and symbol_manifest.json, with exact per-pin Visio Connection Points and LockAspect.

.USAGE
  Run in PowerShell on Windows (with Microsoft Visio installed):
    powershell -ExecutionPolicy Bypass -File .\build_visio_stencil.ps1
#>

$ErrorActionPreference = "Stop"
$VisioDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RootDir  = Split-Path -Parent $VisioDir
$SvgDir   = Join-Path $RootDir "svg"
$ManifestPath = Join-Path $RootDir "drawio-skill\references\symbol_manifest.json"
$OutPath  = Join-Path $VisioDir "digital_ic_dft_stencil_com.vssx"

$manifest = Get-Content $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
$visio = New-Object -ComObject Visio.Application
$visio.Visible = $false

try {
    # visOpenRW = 32, visAddStencil = 1 (create new blank .vssx stencil)
    $stencil = $visio.Documents.AddEx("", 0, 1)
    $scale = 0.01  # 100 SVG px = 1.00 inch (20px pin stub = 0.20 in)

    $count = 0
    foreach ($prop in $manifest.symbols.PSObject.Properties) {
        $sym = $prop.Value
        $svgFile = Join-Path $SvgDir "$($sym.name).svg"
        if (-not (Test-Path $svgFile)) { continue }

        $master = $stencil.Masters.Add()
        $master.Name = $sym.title
        $master.NameU = $sym.name
        $master.IconUpdate = $true

        $mEdit = $master.Open()
        try {
            $shp = $mEdit.Import($svgFile)
            $wIn = [double]$sym.w * $scale
            $hIn = [double]$sym.h * $scale
            $shp.CellsU("Width").FormulaU  = "$wIn in"
            $shp.CellsU("Height").FormulaU = "$hIn in"
            $shp.CellsU("PinX").FormulaU   = "$($wIn / 2.0) in"
            $shp.CellsU("PinY").FormulaU   = "$($hIn / 2.0) in"
            $shp.CellsU("LockAspect").FormulaU = "1"

            # Add exact Visio Connection Points (visSectionConnectionPts = 7) at every pin tip
            if (-not $shp.SectionExists(7, 0)) {
                [void]$shp.AddSection(7)
            }
            $rowIdx = 0
            foreach ($pinProp in $sym.pins.PSObject.Properties) {
                $px = [double]$pinProp.Value[0]
                $py = [double]$pinProp.Value[1]
                $vy = 1.0 - $py  # Flip SVG top-down Y to Visio bottom-up Y
                [void]$shp.AddRow(7, $rowIdx, 153) # visTagCnnctPt = 153
                $shp.CellsSRC(7, $rowIdx, 0).FormulaU = "Width*$px"
                $shp.CellsSRC(7, $rowIdx, 1).FormulaU = "Height*$vy"
                $shp.CellsSRC(7, $rowIdx, 2).FormulaU = $(if ($px -eq 0) { "-1" } elseif ($px -eq 1) { "1" } else { "0" })
                $shp.CellsSRC(7, $rowIdx, 3).FormulaU = $(if ($py -eq 0) { "1" } elseif ($py -eq 1) { "-1" } else { "0" })
                $rowIdx++
            }
            $mEdit.CenterDrawing()
        } finally {
            $mEdit.Close()
        }
        $count++
    }

    $stencil.SaveAs($OutPath)
    $stencil.Close()
    Write-Host "OK: Built $OutPath ($count masters with exact pin Connection Points)." -ForegroundColor Green
} finally {
    $visio.Quit()
}
