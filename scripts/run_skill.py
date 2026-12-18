#!/usr/bin/env python3
"""Python runner and input validator for sls-nps-csat-feedback-loop."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
