<#
.SYNOPSIS
PowerShell runner for standalone skill repository ads-ab-test-statistical-significance.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ads-ab-test-statistical-significance'
)

$ErrorActionPreference = 'Stop'
$SkillId = '143'
$SkillSlug = 'ads-ab-test-statistical-significance'
$RepoUrl = 'https://github.com/vbc-official/ads-ab-test-statistical-significance.git'

$RequiredInputs = @(
    @{ Field = 'Giả thuyết thử nghiệm (Hypothesis)'; Detail = 'Biến số duy nhất cần kiểm tra (ví dụ: Đổi nút CTA từ Xanh sang Cam, hoặc Hook A vs Hook B).' },
    @{ Field = 'Tỷ lệ chuyển đổi nền (Baseline CR/CTR)'; Detail = 'Tỷ lệ chuyển đổi hoặc CTR trung bình hiện tại của phiên bản gốc (Control A).' },
    @{ Field = 'Mức cải thiện kỳ vọng (MDE)'; Detail = 'Mức tăng tối thiểu mong muốn phát hiện được (ví dụ: tăng tương đối +20% từ CR 2.0% lên 2.4%).' },
    @{ Field = 'Lưu lượng & Ngân sách khả dụng'; Detail = 'Số lượt click/hiển thị trung bình mỗi ngày và thời gian dự kiến chạy test.' }
)
$Checklist = @(
    'Phiếu thiết kế A/B Test (Giả thuyết, 1 Biến số cô lập, KPI chính, Guardrail Metrics).',
    'Bảng tính Cỡ mẫu (Sample Size) và Số ngày chạy tối thiểu theo ngân sách hiện tại.',
    'Hướng dẫn cấu hình chia traffic 50/50 sạch trên Meta/Google/Landing Page.',
    'Mẫu báo cáo kết quả kiểm định thống kê (CR nhánh A vs B, Lift %, p-value, Quyết định).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế A/B Testing quảng cáo đạt ý nghĩa thống kê 95%'
            Category = 'Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
