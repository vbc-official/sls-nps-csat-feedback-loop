#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="196"
SKILL_SLUG="sls-nps-csat-feedback-loop"
REPO_URL="https://github.com/vbc-official/sls-nps-csat-feedback-loop.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Hành trình khách hàng (Customer Journey)" "Các cột mốc quan trọng: Sau giao hàng/Onboarding, Sau đóng ticket CSKH, Định kỳ 6 tháng/lần."
  printf '  - %s: %s\n' "Kênh gửi khảo sát phù hợp" "Zalo ZNS, Email, In-app popup, Tin nhắn SMS hoặc Link sau cuộc gọi."
  printf '  - %s: %s\n' "Đội ngũ chịu trách nhiệm xử lý" "CSKH/CSM xử lý phản hồi tiêu cực; Product/Vận hành tiếp nhận đề xuất cải tiến."
  printf '  - %s: %s\n' "Mục tiêu điểm chuẩn (Benchmark)" "Mức CSAT và NPS mục tiêu của doanh nghiệp hoặc tham chiếu theo ngành."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản đồ gắn chỉ số CSAT, CES, NPS tương ứng từng điểm chạm trên hành trình khách hàng."
  printf '%s\n' "2. [ ] Bộ mẫu câu hỏi khảo sát ngắn (2-3 câu) cho Email, Zalo ZNS và In-app."
  printf '%s\n' "3. [ ] Quy trình xử lý Inner Loop (48h với Detractors, kích hoạt Referral với Promoters)."
  printf '%s\n' "4. [ ] Mẫu Báo cáo phân tích xu hướng NPS/CSAT và Kế hoạch cải tiến Outer Loop hàng tháng."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
