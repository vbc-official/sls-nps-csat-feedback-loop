#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "196",
  "slug": "sls-nps-csat-feedback-loop",
  "title": "Triển khai đo lường hài lòng khách hàng NPS/CSAT và cải tiến dịch vụ",
  "description": "Thiết lập hệ thống đo lường trải nghiệm khách hàng toàn diện bằng các chỉ số CSAT, CES và NPS tại các điểm chạm quan trọng, kết hợp quy trình đóng vòng phản hồi (Closed-loop Feedback) để biến góp ý thành hành động cải tiến sản phẩm/dịch vụ.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Hành trình khách hàng (Customer Journey)",
      "detail": "Các cột mốc quan trọng: Sau giao hàng/Onboarding, Sau đóng ticket CSKH, Định kỳ 6 tháng/lần."
    },
    {
      "field": "Kênh gửi khảo sát phù hợp",
      "detail": "Zalo ZNS, Email, In-app popup, Tin nhắn SMS hoặc Link sau cuộc gọi."
    },
    {
      "field": "Đội ngũ chịu trách nhiệm xử lý",
      "detail": "CSKH/CSM xử lý phản hồi tiêu cực; Product/Vận hành tiếp nhận đề xuất cải tiến."
    },
    {
      "field": "Mục tiêu điểm chuẩn (Benchmark)",
      "detail": "Mức CSAT và NPS mục tiêu của doanh nghiệp hoặc tham chiếu theo ngành."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chọn đúng chỉ số cho từng điểm chạm (Touchpoint Mapping)",
      "actions": [
        "Gắn CSAT (thang 1-5) ngay sau khi đóng ticket hỗ trợ hoặc sau khi giao hàng/hoàn tất Onboarding.",
        "Gắn CES (thang 1-5 hoặc 1-7) sau các quy trình tự phục vụ/đổi trả; gửi NPS (thang 0-10) định kỳ 6 tháng/lần để đo lòng trung thành tổng thể."
      ]
    },
    {
      "stepTitle": "Thiết kế bảng hỏi siêu ngắn tối đa 2-3 câu",
      "actions": [
        "Câu 1: Câu hỏi chấm điểm chuẩn (Ví dụ NPS: 'Mức độ sẵn sàng giới thiệu dịch vụ cho bạn bè/đồng nghiệp?').",
        "Câu 2: Câu hỏi mở tùy chọn lý do chấm điểm; tránh gửi bảng khảo sát dài 15-20 câu khiến khách hàng bỏ dở."
      ]
    },
    {
      "stepTitle": "Thiết lập Vòng lặp xử lý cá nhân (Inner Loop) trong 48 giờ",
      "actions": [
        "Với nhóm Phê bình (Detractors: NPS 0-6 hoặc CSAT 1-2): Hệ thống báo động cho Quản lý/CSM liên hệ xin lỗi và tìm hiểu nguyên nhân trong vòng <= 24-48 giờ.",
        "Với nhóm Ủng hộ (Promoters: NPS 9-10 hoặc CSAT 5): Gửi lời cảm ơn và khéo léo mời viết đánh giá công khai hoặc tham gia chương trình giới thiệu bạn bè (Referral)."
      ]
    },
    {
      "stepTitle": "Triển khai Vòng lặp cải tiến hệ thống (Outer Loop)",
      "actions": [
        "Phân loại toàn bộ góp ý theo chủ đề (Sản phẩm, Giá cả, Giao vận, Thái độ phục vụ) hàng tháng.",
        "Đưa top 3 vấn đề gây mất điểm nhiều nhất vào cuộc họp liên phòng ban (Sales - CSKH - Sản phẩm) để sửa lỗi tận gốc."
      ]
    },
    {
      "stepTitle": "Thông báo lại cải tiến cho khách hàng (Close the Loop)",
      "actions": [
        "Khi đã khắc phục xong một vấn đề nhiều khách hàng góp ý, gửi thông báo ngắn cho nhóm khách hàng đã góp ý để họ thấy ý kiến của mình được lắng nghe.",
        "Đo lường lại điểm CSAT/NPS sau 30-60 ngày áp dụng cải tiến để xác nhận mức độ hài lòng thực sự tăng lên."
      ]
    }
  ],
  "rules": [
    "Công thức NPS = % Promoters (điểm 9-10) - % Detractors (điểm 0-6). Thang điểm từ -100 đến +100 (nhóm Passive 7-8 không tính vào hiệu số nhưng tính vào mẫu số).",
    "Công thức CSAT (%) = (Số phản hồi đánh giá 4 và 5 trên thang 5 / Tổng số phản hồi) x 100%.",
    "Quy tắc Tần suất (Survey Fatigue): Không gửi quá 1 khảo sát NPS trong vòng 90 ngày cho cùng một khách hàng để tránh gây phiền hà."
  ],
  "pitfalls": [
    "Thu thập điểm CSAT/NPS về chỉ để làm đẹp báo cáo cuối năm hoặc trừ lương nhân viên mà không liên hệ xử lý cho các khách hàng chấm điểm thấp.",
    "Nhân viên Sales/CSKH nài nỉ khách hàng 'Cho em xin 10 điểm nhé' làm sai lệch hoàn toàn dữ liệu đo lường thực tế.",
    "Thiết kế khảo sát quá dài hoặc bắt buộc đăng nhập nhiều bước khiến tỷ lệ phản hồi cực thấp."
  ],
  "checklist": [
    "Bản đồ gắn chỉ số CSAT, CES, NPS tương ứng từng điểm chạm trên hành trình khách hàng.",
    "Bộ mẫu câu hỏi khảo sát ngắn (2-3 câu) cho Email, Zalo ZNS và In-app.",
    "Quy trình xử lý Inner Loop (48h với Detractors, kích hoạt Referral với Promoters).",
    "Mẫu Báo cáo phân tích xu hướng NPS/CSAT và Kế hoạch cải tiến Outer Loop hàng tháng."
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
