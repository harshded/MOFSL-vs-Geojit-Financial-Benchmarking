Add-Type -AssemblyName System.Drawing

$outDir = "C:\Users\harsh\Documents\TP\Mit\portfolio_staging\07-mofsl-vs-geojit-financial-benchmarking\assets\charts"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function New-Canvas {
    param([int]$W = 1280, [int]$H = 720)
    $bmp = New-Object System.Drawing.Bitmap($W, $H)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.Clear([System.Drawing.Color]::White)
    return @{ Bmp = $bmp; G = $g; W = $W; H = $H }
}

$fontTitle    = New-Object System.Drawing.Font("Segoe UI", 20, [System.Drawing.FontStyle]::Bold)
$fontSubtitle = New-Object System.Drawing.Font("Segoe UI", 11, [System.Drawing.FontStyle]::Regular)
$fontAxis     = New-Object System.Drawing.Font("Segoe UI", 10, [System.Drawing.FontStyle]::Bold)
$fontLabel    = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Regular)
$fontVal      = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Bold)
$fontFoot     = New-Object System.Drawing.Font("Segoe UI", 8.5, [System.Drawing.FontStyle]::Italic)

$brushNavy   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(29, 78, 216))   # MOFSL
$brushTeal   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(13, 148, 136))  # Geojit
$brushAmber  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(217, 119, 6))   # Accent
$brushDark   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(15, 23, 42))
$brushMuted  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(71, 85, 105))
$penGrid     = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(226, 232, 240), 1)
$penAxis     = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(100, 116, 139), 1.5)
$penNavy     = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(29, 78, 216), 3.0)
$penTeal     = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(13, 148, 136), 3.0)
$penNavyDash = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(29, 78, 216), 2.2)
$penNavyDash.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash
$penTealDash = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(13, 148, 136), 2.2)
$penTealDash.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash

$sfCenter = New-Object System.Drawing.StringFormat
$sfCenter.Alignment = [System.Drawing.StringAlignment]::Center
$sfRight = New-Object System.Drawing.StringFormat
$sfRight.Alignment = [System.Drawing.StringAlignment]::Far

# ==============================================================================
# CHART 1: Revenue Growth Trajectory (FY19-FY24) + CAGRs
# ==============================================================================
$c = New-Canvas
$g = $c.G
$g.DrawString("Revenue Trajectory: MOFSL vs. Geojit (FY2019-FY2024)", $fontTitle, $brushDark, 60, 28)
$g.DrawString("MOFSL FY19-24 CAGR: 28.55% (Rs 1,324 Cr -> Rs 4,648 Cr)  |  Geojit FY19-24 CAGR: 21.38% (Rs 286 Cr -> Rs 753 Cr)", $fontSubtitle, $brushMuted, 60, 64)

$left = 100; $top = 130; $right = 1210; $bottom = 610; $plotW = $right - $left; $plotH = $bottom - $top
$maxY = 5000.0
for ($v = 0; $v -le 5000; $v += 1000) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString("Rs $($v.ToString('N0'))", $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom)
$g.DrawLine($penAxis, $left, $top, $left, $bottom)

$years = @("FY19", "FY20", "FY21", "FY22", "FY23", "FY24")
$mRev  = @(1324.03, 1429.78, 2227.20, 2619.18, 2858.46, 4647.83)
$gRev  = @(285.94,  289.89,  407.11,  482.83,  434.04,  753.31)

$slotW = $plotW / $years.Count
$barW = 54
for ($i = 0; $i -lt $years.Count; $i++) {
    $cx = $left + ($i + 0.5) * $slotW
    $mH = ($mRev[$i] / $maxY) * $plotH
    $gH = ($gRev[$i] / $maxY) * $plotH

    $g.FillRectangle($brushNavy, [float]($cx - $barW - 4), [float]($bottom - $mH), [float]$barW, [float]$mH)
    $g.FillRectangle($brushTeal, [float]($cx + 4), [float]($bottom - $gH), [float]$barW, [float]$gH)

    $g.DrawString([math]::Round($mRev[$i]).ToString("N0"), $fontVal, $brushNavy, [float]($cx - $barW/2 - 4), [float]($bottom - $mH - 22), $sfCenter)
    $g.DrawString([math]::Round($gRev[$i]).ToString("N0"), $fontVal, $brushTeal, [float]($cx + $barW/2 + 4), [float]($bottom - $gH - 22), $sfCenter)
    $g.DrawString($years[$i], $fontAxis, $brushDark, [float]$cx, [float]($bottom + 12), $sfCenter)
}

# Legend
$g.FillRectangle($brushNavy, 900, 96, 18, 14)
$g.DrawString("MOFSL (Rs Cr)", $fontAxis, $brushDark, 924, 93)
$g.FillRectangle($brushTeal, 1060, 96, 18, 14)
$g.DrawString("Geojit (Rs Cr)", $fontAxis, $brushDark, 1084, 93)

$g.DrawString("Source: CMIE ProwessIQ & Company Annual Reports (FY19-FY24 post-merger comparable window).", $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "01_revenue_cagr_trajectory.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 2: Profitability & Efficiency (ROE & ROA, FY19-FY24)
# ==============================================================================
$c = New-Canvas
$g = $c.G
$g.DrawString("Profitability & Asset Efficiency: ROE vs. ROA (FY2019-FY2024)", $fontTitle, $brushDark, 60, 28)
$g.DrawString("MOFSL leads FY24 ROE (25.19% via 1.14x D/E leverage)  |  Geojit leads FY24 ROA (9.30% asset-light model)", $fontSubtitle, $brushMuted, 60, 64)

$maxY = 30.0
for ($v = 0; $v -le 30; $v += 5) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString("$v%", $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom)
$g.DrawLine($penAxis, $left, $top, $left, $bottom)

$mRoe = @(12.43, 7.12, 20.76, 16.66, 12.77, 25.19)
$gRoe = @(6.02, 10.09, 24.55, 25.42, 15.42, 19.74)
$mRoa = @(5.96, 3.25, 9.52, 6.93, 4.42, 8.26)
$gRoa = @(3.48, 5.16, 13.36, 13.01, 7.68, 9.30)

function Draw-Series {
    param($vals, $pen, $brush, $offsets)
    [System.Drawing.PointF[]]$pts = @()
    for ($i = 0; $i -lt $vals.Count; $i++) {
        $px = [float]($left + ($i + 0.5) * $slotW)
        $py = [float]($bottom - ($vals[$i] / $maxY) * $plotH)
        $pts += New-Object System.Drawing.PointF($px, $py)
    }
    $g.DrawLines($pen, [System.Drawing.PointF[]]$pts)
    for ($i = 0; $i -lt $pts.Count; $i++) {
        $g.FillEllipse($brush, $pts[$i].X - 5, $pts[$i].Y - 5, 10, 10)
        $g.DrawString("$($vals[$i].ToString('0.0'))%", $fontVal, $brush, $pts[$i].X, $pts[$i].Y + $offsets[$i], $sfCenter)
    }
}

Draw-Series $mRoe $penNavy $brushNavy @(-24, -24, -24, -24, 12, -24)
Draw-Series $gRoe $penTeal $brushTeal @(-24, -24, -24, -24, -24, 12)
Draw-Series $mRoa $penNavyDash $brushNavy @(12, 12, 12, 12, 12, 12)
Draw-Series $gRoa $penTealDash $brushTeal @(14, 12, -24, -24, -24, -24)

for ($i = 0; $i -lt $years.Count; $i++) {
    $cx = $left + ($i + 0.5) * $slotW
    $g.DrawString($years[$i], $fontAxis, $brushDark, [float]$cx, [float]($bottom + 12), $sfCenter)
}

# Legend
$g.DrawLine($penNavy, 560, 102, 595, 102); $g.DrawString("MOFSL ROE", $fontAxis, $brushDark, 602, 93)
$g.DrawLine($penTeal, 720, 102, 755, 102); $g.DrawString("Geojit ROE", $fontAxis, $brushDark, 762, 93)
$g.DrawLine($penNavyDash, 880, 102, 915, 102); $g.DrawString("MOFSL ROA", $fontAxis, $brushDark, 922, 93)
$g.DrawLine($penTealDash, 1040, 102, 1075, 102); $g.DrawString("Geojit ROA", $fontAxis, $brushDark, 1082, 93)

$g.DrawString("Source: CMIE ProwessIQ & Company Annual Reports (FY19-FY24). Dashed lines denote ROA; solid lines denote ROE.", $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "02_profitability_roe_roa_comparison.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 3: Pre-Pandemic vs. Pandemic vs. Post-Pandemic Regime Shift
# ==============================================================================
$c = New-Canvas
$g = $c.G
$g.DrawString("Structural Scale-Up Across Market Regimes (FY17-FY24)", $fontTitle, $brushDark, 60, 28)
$g.DrawString("Post-Pandemic average revenue rose 3.55x for MOFSL (Rs 951 -> Rs 3,375 Cr) and 1.88x for Geojit (Rs 296 -> Rs 557 Cr)", $fontSubtitle, $brushMuted, 60, 64)

$maxY = 3800.0
for ($v = 0; $v -le 3500; $v += 500) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString("Rs $($v.ToString('N0'))", $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom)
$g.DrawLine($penAxis, $left, $top, $left, $bottom)

$regimes = @("Pre-Pandemic`n(FY17-FY19)", "Pandemic`n(FY20-FY21)", "Post-Pandemic`n(FY22-FY24)")
$mRegRev = @(951.26, 1828.49, 3375.16)
$gRegRev = @(295.67, 348.50, 556.73)
$mRegRoe = @("ROE 14.0%", "ROE 13.9%", "ROE 18.2%")
$gRegRoe = @("ROE 10.4%", "ROE 17.3%", "ROE 20.2%")

$rSlotW = $plotW / 3
$rBarW = 100
for ($i = 0; $i -lt 3; $i++) {
    $cx = $left + ($i + 0.5) * $rSlotW
    $mH = ($mRegRev[$i] / $maxY) * $plotH
    $gH = ($gRegRev[$i] / $maxY) * $plotH

    $g.FillRectangle($brushNavy, [float]($cx - $rBarW - 10), [float]($bottom - $mH), [float]$rBarW, [float]$mH)
    $g.FillRectangle($brushTeal, [float]($cx + 10), [float]($bottom - $gH), [float]$rBarW, [float]$gH)

    $g.DrawString("Rs $([math]::Round($mRegRev[$i]).ToString('N0')) Cr", $fontVal, $brushNavy, [float]($cx - $rBarW/2 - 10), [float]($bottom - $mH - 36), $sfCenter)
    $g.DrawString($mRegRoe[$i], $fontLabel, $brushMuted, [float]($cx - $rBarW/2 - 10), [float]($bottom - $mH - 18), $sfCenter)

    $g.DrawString("Rs $([math]::Round($gRegRev[$i]).ToString('N0')) Cr", $fontVal, $brushTeal, [float]($cx + $rBarW/2 + 10), [float]($bottom - $gH - 36), $sfCenter)
    $g.DrawString($gRegRoe[$i], $fontLabel, $brushMuted, [float]($cx + $rBarW/2 + 10), [float]($bottom - $gH - 18), $sfCenter)

    $g.DrawString($regimes[$i], $fontAxis, $brushDark, [float]$cx, [float]($bottom + 10), $sfCenter)
}

$g.FillRectangle($brushNavy, 880, 96, 18, 14); $g.DrawString("MOFSL Avg Revenue", $fontAxis, $brushDark, 904, 93)
$g.FillRectangle($brushTeal, 1060, 96, 18, 14); $g.DrawString("Geojit Avg Revenue", $fontAxis, $brushDark, 1084, 93)
$g.DrawString("Source: CMIE ProwessIQ & Capstone Period Analysis (Table 24). Annotations show period-average ROE.", $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "03_regime_shift_pre_vs_post_pandemic.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 4: Macro Sensitivity Scatter — Nifty 50 Return vs. Revenue YoY Growth
# ==============================================================================
$c = New-Canvas
$g = $c.G
$g.DrawString("Macro-Cycle Sensitivity: Nifty 50 Return vs. Revenue YoY Growth", $fontTitle, $brushDark, 60, 28)
$g.DrawString("Stationary YoY Growth Specification (FY19-FY24): MOFSL r = 0.70 (beta = 0.61)  |  Geojit r = 0.57 (beta = 0.60)", $fontSubtitle, $brushMuted, 60, 64)

$minX = -35.0; $maxX = 80.0
$minY = -25.0; $maxY = 85.0

function Map-X($val) { return [float]($left + (($val - $minX) / ($maxX - $minX)) * $plotW) }
function Map-Y($val) { return [float]($bottom - (($val - $minY) / ($maxY - $minY)) * $plotH) }

for ($vx = -20; $vx -le 80; $vx += 20) {
    $px = Map-X $vx
    $g.DrawLine($penGrid, $px, $top, $px, $bottom)
    $g.DrawString("$vx%", $fontLabel, $brushMuted, $px, $bottom + 10, $sfCenter)
}
for ($vy = -20; $vy -le 80; $vy += 20) {
    $py = Map-Y $vy
    $g.DrawLine($penGrid, $left, $py, $right, $py)
    $g.DrawString("$vy%", $fontLabel, $brushMuted, $left - 10, $py - 8, $sfRight)
}

# Zero lines
$g.DrawLine($penAxis, (Map-X 0), $top, (Map-X 0), $bottom)
$g.DrawLine($penAxis, $left, (Map-Y 0), $right, (Map-Y 0))

$nifty = @(14.90, -26.00, 70.90, 18.90, -0.60, 28.60)
$mYoy  = @(-4.99, 7.99, 55.77, 17.60, 9.14, 62.60)
$gYoy  = @(-14.47, 1.38, 40.44, 18.60, -10.11, 73.56)

# Exact OLS trendlines computed from verified FY19-FY24 series:
# MOFSL: alpha = 13.90, beta = 0.6066
# Geojit: alpha = 7.53, beta = 0.6018
$g.DrawLine($penNavyDash, (Map-X -30), (Map-Y (13.90 + 0.6066 * (-30))), (Map-X 75), (Map-Y (13.90 + 0.6066 * 75)))
$g.DrawLine($penTealDash, (Map-X -30), (Map-Y (7.53  + 0.6018 * (-30))), (Map-X 75), (Map-Y (7.53  + 0.6018 * 75)))

for ($i = 0; $i -lt $years.Count; $i++) {
    $mx = Map-X $nifty[$i]; $my = Map-Y $mYoy[$i]
    $gx = Map-X $nifty[$i]; $gy = Map-Y $gYoy[$i]

    $g.FillEllipse($brushNavy, $mx - 7, $my - 7, 14, 14)
    $g.FillRectangle($brushTeal, $gx - 6, $gy - 6, 12, 12)

    $mOff = -24; $gOff = 10
    if ($years[$i] -eq "FY24") { $mOff = 12; $gOff = -24 }
    if ($years[$i] -eq "FY22") { $mOff = 12; $gOff = -24 }

    $g.DrawString("M-$($years[$i])", $fontVal, $brushNavy, $mx, $my + $mOff, $sfCenter)
    $g.DrawString("G-$($years[$i])", $fontVal, $brushTeal, $gx, $gy + $gOff, $sfCenter)
}

$g.DrawString("Nifty 50 Annual Return (%)", $fontAxis, $brushDark, [float](($left + $right)/2), $bottom + 36, $sfCenter)
$g.FillEllipse($brushNavy, 830, 96, 14, 14); $g.DrawString("MOFSL YoY % (OLS fit)", $fontAxis, $brushDark, 850, 93)
$g.FillRectangle($brushTeal, 1035, 96, 14, 14); $g.DrawString("Geojit YoY % (OLS fit)", $fontAxis, $brushDark, 1055, 93)
$g.DrawString("Source: CMIE Economic Outlook (Nifty 50) & CMIE ProwessIQ (Company Revenues, FY19-FY24).", $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "04_macro_nifty_sensitivity_scatter.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

Write-Output "Generated 4 charts successfully in $outDir"
