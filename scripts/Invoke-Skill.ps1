<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-nps-csat-feedback-loop.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-nps-csat-feedback-loop'
)

$ErrorActionPreference = 'Stop'
$SkillId = '196'
$SkillSlug = 'sls-nps-csat-feedback-loop'
$RepoUrl = 'https://github.com/vbc-official/sls-nps-csat-feedback-loop.git'

$RequiredInputs = @(
    @{ Field = 'Hành trình khách hàng (Customer Journey)'; Detail = 'Các cột mốc quan trọng: Sau giao hàng/Onboarding, Sau đóng ticket CSKH, Định kỳ 6 tháng/lần.' },
    @{ Field = 'Kênh gửi khảo sát phù hợp'; Detail = 'Zalo ZNS, Email, In-app popup, Tin nhắn SMS hoặc Link sau cuộc gọi.' },
    @{ Field = 'Đội ngũ chịu trách nhiệm xử lý'; Detail = 'CSKH/CSM xử lý phản hồi tiêu cực; Product/Vận hành tiếp nhận đề xuất cải tiến.' },
    @{ Field = 'Mục tiêu điểm chuẩn (Benchmark)'; Detail = 'Mức CSAT và NPS mục tiêu của doanh nghiệp hoặc tham chiếu theo ngành.' }
)
$Checklist = @(
    'Bản đồ gắn chỉ số CSAT, CES, NPS tương ứng từng điểm chạm trên hành trình khách hàng.',
    'Bộ mẫu câu hỏi khảo sát ngắn (2-3 câu) cho Email, Zalo ZNS và In-app.',
    'Quy trình xử lý Inner Loop (48h với Detractors, kích hoạt Referral với Promoters).',
    'Mẫu Báo cáo phân tích xu hướng NPS/CSAT và Kế hoạch cải tiến Outer Loop hàng tháng.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Triển khai đo lường hài lòng khách hàng NPS/CSAT và cải tiến dịch vụ'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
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
