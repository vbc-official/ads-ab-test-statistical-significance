#!/usr/bin/env python3
"""Python runner and input validator for ads-ab-test-statistical-significance."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "143",
  "slug": "ads-ab-test-statistical-significance",
  "title": "Thiết kế A/B Testing quảng cáo đạt ý nghĩa thống kê 95%",
  "description": "Hướng dẫn thiết kế thử nghiệm A/B Testing cho quảng cáo và Landing Page đúng chuẩn thống kê (cô lập 1 biến số, tính cỡ mẫu tối thiểu, kiểm tra p-value < 0.05 / độ tin cậy 95%) để tránh kết luận sai lầm từ nhiễu ngẫu nhiên.",
  "category": "Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Giả thuyết thử nghiệm (Hypothesis)",
      "detail": "Biến số duy nhất cần kiểm tra (ví dụ: Đổi nút CTA từ Xanh sang Cam, hoặc Hook A vs Hook B)."
    },
    {
      "field": "Tỷ lệ chuyển đổi nền (Baseline CR/CTR)",
      "detail": "Tỷ lệ chuyển đổi hoặc CTR trung bình hiện tại của phiên bản gốc (Control A)."
    },
    {
      "field": "Mức cải thiện kỳ vọng (MDE)",
      "detail": "Mức tăng tối thiểu mong muốn phát hiện được (ví dụ: tăng tương đối +20% từ CR 2.0% lên 2.4%)."
    },
    {
      "field": "Lưu lượng & Ngân sách khả dụng",
      "detail": "Số lượt click/hiển thị trung bình mỗi ngày và thời gian dự kiến chạy test."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phát biểu giả thuyết chuẩn và cô lập đúng 1 biến số",
      "actions": [
        "Viết giả thuyết theo mẫu: 'Nếu thay đổi [Biến X] cho [Đối tượng Y], thì chỉ số [KPI Z] sẽ tăng [MDE%] vì [Lý do hành vi]'.",
        "Đảm bảo A và B chỉ khác nhau đúng 1 biến số tại một thời điểm (không đổi cùng lúc cả Creative, Targeting lẫn Landing Page)."
      ]
    },
    {
      "stepTitle": "Tính toán cỡ mẫu (Sample Size) và thời gian chạy tối thiểu",
      "actions": [
        "Tính số lượng mẫu cần thiết cho mỗi nhánh (Control A và Variant B) dựa trên Baseline CR, MDE, Power 80% và Confidence 95%.",
        "Quy đổi cỡ mẫu ra số ngày chạy tối thiểu dựa trên lưu lượng ngày (luôn chạy đủ bội số của 7 ngày để loại bỏ sai lệch hành vi đầu tuần vs cuối tuần)."
      ]
    },
    {
      "stepTitle": "Thiết lập phân tách lưu lượng công bằng (50/50 Split)",
      "actions": [
        "Trên Ads: dùng tính năng A/B Test chính thức của Meta/Google để chia đều 50/50 người dùng và tránh trùng lặp hiển thị (không tự tạo 2 Ad Set chạy song song vì dễ tự tranh thầu).",
        "Trên Landing Page: dùng công cụ chia traffic 50/50 theo cookie/session nhất quán để 1 người không thấy cả 2 phiên bản."
      ]
    },
    {
      "stepTitle": "Giám sát kỷ luật (Không 'Peeking' dừng test sớm)",
      "actions": [
        "Tuyệt đối không dừng thử nghiệm giữa chừng chỉ vì thấy nhánh B đang dẫn trước ở ngày thứ 2-3 (hiện tượng Peeking Problem làm tăng tỷ lệ dương tính giả).",
        "Chỉ kiểm tra các chỉ số an toàn (Guardrail Metrics: lỗi kỹ thuật, bounce rate tăng đột biến) trong khi chờ đủ cỡ mẫu."
      ]
    },
    {
      "stepTitle": "Kiểm định kết quả (Z-Test) và ra quyết định triển khai",
      "actions": [
        "Khi đạt đủ cỡ mẫu và thời gian, tính p-value / Confidence Level: chỉ công nhận thắng cuộc khi Confidence >= 95% (p-value <= 0.05).",
        "Nếu kết quả không có ý nghĩa thống kê (Inconclusive), giữ nguyên bản gốc hoặc thiết kế biến thể có tác động lớn hơn (Higher MDE) cho vòng test tiếp theo."
      ]
    }
  ],
  "rules": [
    "Công thức ước lượng nhanh cỡ mẫu mỗi nhánh (Power 80%, Significance 95%): n ≈ 16 * p * (1 - p) / (delta^2), với p là Baseline CR và delta là chênh lệch tuyệt đối.",
    "Ví dụ: Baseline CR = 2% (0.02), muốn phát hiện mức tăng tương đối 25% (lên 2.5%, delta = 0.005) -> n ≈ 16 * 0.02 * 0.98 / (0.005^2) ≈ 12.544 clicks mỗi nhánh.",
    "Điều kiện kết luận thắng: Đạt đủ cỡ mẫu dự kiến AND Confidence Level >= 95% AND chạy tối thiểu 7 ngày."
  ],
  "pitfalls": [
    "Dừng test khi mới có 5-10 chuyển đổi mỗi bên, dẫn đến chọn nhầm phiên bản thua kém do may rủi ngẫu nhiên.",
    "Thay đổi 3-4 yếu tố cùng lúc (ảnh mới + tiêu đề mới + giá mới) khiến khi thắng hoặc thua đều không biết yếu tố nào tạo ra tác động.",
    "Chạy 2 Ad Set giống nhau trên Meta để 'test A/B' thay vì dùng công cụ Experiments, làm thuật toán tự dồn tiền lệch ngay từ đầu."
  ],
  "checklist": [
    "Phiếu thiết kế A/B Test (Giả thuyết, 1 Biến số cô lập, KPI chính, Guardrail Metrics).",
    "Bảng tính Cỡ mẫu (Sample Size) và Số ngày chạy tối thiểu theo ngân sách hiện tại.",
    "Hướng dẫn cấu hình chia traffic 50/50 sạch trên Meta/Google/Landing Page.",
    "Mẫu báo cáo kết quả kiểm định thống kê (CR nhánh A vs B, Lift %, p-value, Quyết định)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
