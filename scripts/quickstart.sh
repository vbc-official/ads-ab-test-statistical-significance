#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="143"
SKILL_SLUG="ads-ab-test-statistical-significance"
REPO_URL="https://github.com/vbc-official/ads-ab-test-statistical-significance.git"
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
  printf '  - %s: %s\n' "Giả thuyết thử nghiệm (Hypothesis)" "Biến số duy nhất cần kiểm tra (ví dụ: Đổi nút CTA từ Xanh sang Cam, hoặc Hook A vs Hook B)."
  printf '  - %s: %s\n' "Tỷ lệ chuyển đổi nền (Baseline CR/CTR)" "Tỷ lệ chuyển đổi hoặc CTR trung bình hiện tại của phiên bản gốc (Control A)."
  printf '  - %s: %s\n' "Mức cải thiện kỳ vọng (MDE)" "Mức tăng tối thiểu mong muốn phát hiện được (ví dụ: tăng tương đối +20% từ CR 2.0% lên 2.4%)."
  printf '  - %s: %s\n' "Lưu lượng & Ngân sách khả dụng" "Số lượt click/hiển thị trung bình mỗi ngày và thời gian dự kiến chạy test."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Phiếu thiết kế A/B Test (Giả thuyết, 1 Biến số cô lập, KPI chính, Guardrail Metrics)."
  printf '%s\n' "2. [ ] Bảng tính Cỡ mẫu (Sample Size) và Số ngày chạy tối thiểu theo ngân sách hiện tại."
  printf '%s\n' "3. [ ] Hướng dẫn cấu hình chia traffic 50/50 sạch trên Meta/Google/Landing Page."
  printf '%s\n' "4. [ ] Mẫu báo cáo kết quả kiểm định thống kê (CR nhánh A vs B, Lift %, p-value, Quyết định)."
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
