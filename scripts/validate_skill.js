#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
