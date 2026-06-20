# =============================================================================
#  SDG-3 Guard | 메디컬 내비게이션 전문가 시스템
#  연계 SDG: 목표 3번 — 건강과 웰빙 (Good Health and Well-being)
#  개발 환경: Python 3.10+ / Streamlit 1.32+
#  실행 방법: streamlit run sdg3_guard.py
# =============================================================================

import streamlit as st

# ──────────────────────────────────────────────────────────────────────────────
# [섹션 1] 페이지 설정 및 전역 CSS 스타일
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SDG-3 Guard | 메디컬 내비게이션",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.main { background-color: #f0f4f8; }
h1, h2, h3 { font-family: 'Noto Sans KR', sans-serif; }

.banner {
    background: linear-gradient(135deg, #1a3a5c 0%, #0d6efd 100%);
    color: white;
    padding: 28px 36px;
    border-radius: 16px;
    margin-bottom: 24px;
    box-shadow: 0 6px 24px rgba(13,110,253,0.25);
}
.banner h1 { color: white; margin: 0; font-size: 2.0rem; }
.banner p  { color: rgba(255,255,255,0.85); margin: 6px 0 0; font-size: 1.0rem; }

.step-badge {
    display: inline-block;
    background: #0d6efd;
    color: white;
    border-radius: 50%;
    width: 32px; height: 32px;
    line-height: 32px;
    text-align: center;
    font-weight: bold;
    margin-right: 10px;
}
.step-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #1a3a5c;
    margin-bottom: 12px;
}

.triage-red {
    background: linear-gradient(135deg, #dc3545, #c0392b);
    color: white;
    padding: 20px 28px;
    border-radius: 14px;
    font-size: 1.4rem;
    font-weight: 800;
    text-align: center;
    box-shadow: 0 4px 16px rgba(220,53,69,0.4);
    letter-spacing: 1px;
}
.triage-orange {
    background: linear-gradient(135deg, #fd7e14, #e67e22);
    color: white;
    padding: 20px 28px;
    border-radius: 14px;
    font-size: 1.4rem;
    font-weight: 800;
    text-align: center;
    box-shadow: 0 4px 16px rgba(253,126,20,0.4);
    letter-spacing: 1px;
}
.triage-green {
    background: linear-gradient(135deg, #198754, #27ae60);
    color: white;
    padding: 20px 28px;
    border-radius: 14px;
    font-size: 1.4rem;
    font-weight: 800;
    text-align: center;
    box-shadow: 0 4px 16px rgba(25,135,84,0.35);
    letter-spacing: 1px;
}

.dept-card {
    background: white;
    border-left: 5px solid #0d6efd;
    border-radius: 12px;
    padding: 18px 22px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.08);
    margin-bottom: 10px;
}
.dept-card-2 {
    background: white;
    border-left: 5px solid #6c757d;
    border-radius: 12px;
    padding: 18px 22px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.08);
    margin-bottom: 10px;
}
.dept-label {
    font-size: 0.75rem;
    font-weight: 700;
    color: #6c757d;
    letter-spacing: 2px;
    text-transform: uppercase;
}
.dept-name {
    font-size: 1.5rem;
    font-weight: 800;
    color: #1a3a5c;
    margin: 4px 0;
}

.disease-card {
    background: white;
    border-radius: 12px;
    padding: 16px 20px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.07);
    margin-bottom: 8px;
    border: 1px solid #dee2e6;
}

.safety-alert {
    background: linear-gradient(135deg, #fff3cd, #ffe69c);
    border: 3px solid #ffc107;
    border-radius: 16px;
    padding: 28px 36px;
    margin: 20px 0;
    box-shadow: 0 6px 24px rgba(255,193,7,0.3);
}
.safety-alert h2 { color: #7c4400; margin-top: 0; font-size: 1.5rem; }
.safety-alert p, .safety-alert li { color: #5c3400; font-size: 1.05rem; line-height: 1.7; }

.disclaimer {
    background: #f8f9fa;
    border: 1px solid #dee2e6;
    border-radius: 10px;
    padding: 14px 18px;
    font-size: 0.82rem;
    color: #6c757d;
    margin-top: 20px;
}

.section-divider { border: none; border-top: 2px solid #dee2e6; margin: 28px 0; }

.symptom-tag {
    display: inline-block;
    background: #e9ecef;
    color: #495057;
    border-radius: 20px;
    padding: 4px 12px;
    font-size: 0.85rem;
    margin: 3px;
}

.action-box {
    background: white;
    border-radius: 12px;
    padding: 20px 24px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.07);
    border-top: 4px solid #0d6efd;
}
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────────────────────
# [섹션 2] 지식 기반 데이터셋 (Knowledge Base)
# ──────────────────────────────────────────────────────────────────────────────

SYMPTOM_TREE = {
    "머리·목": {
        "두통·어지럼": [
            "갑자기 시작된 극심한 두통",
            "한쪽 얼굴·팔·다리 마비 또는 감각 이상",
            "말이 어눌해지거나 발음 곤란",
            "시야 흐림 또는 한쪽 눈이 안 보임",
            "심한 어지럼증 및 보행 불안",
            "지속적인 박동성 두통 (한쪽만)",
            "빛·소리에 민감함",
            "구역질·구토 동반 두통",
            "두통 전 시각적 전조 증상 (빛 번쩍임)",
        ],
        "귀·코·목": [
            "귀 통증 및 청력 저하",
            "코막힘 및 콧물",
            "인후통 (목 따가움·삼킴 어려움)",
            "목 부위 림프절 부종",
            "귀에서 소리가 남 (이명)",
        ],
    },
    "가슴·심장": {
        "흉통·호흡": [
            "가슴 중앙의 쥐어짜는 듯한 통증",
            "통증이 왼쪽 팔·어깨·턱으로 퍼짐",
            "식은땀·구역질과 함께 오는 흉통",
            "안정 시에도 지속되는 흉통",
            "운동 중 흉통이 나타났다가 쉬면 호전",
            "호흡 시 찌르는 듯한 흉통",
            "발열·기침·가래 동반 흉통",
            "심한 기침 및 호흡 곤란",
            "입술·손끝이 파래짐 (청색증)",
        ],
        "두근거림": [
            "심장이 빠르게 뛰거나 불규칙하게 뜀",
            "갑자기 쓰러질 것 같은 느낌",
            "흉부 두근거림과 어지럼 동반",
        ],
    },
    "배·소화": {
        "복통·소화": [
            "배꼽 주변 통증이 오른쪽 아래로 이동",
            "오른쪽 아랫배를 누르면 심한 통증",
            "발열과 함께 오는 복통",
            "명치 통증 (식후 악화)",
            "속쓰림·트림·소화불량",
            "설사·변비 반복 및 복부 팽만",
            "혈변 또는 검은 변",
            "오심(메스꺼움)·구토",
        ],
        "비뇨·생식": [
            "배뇨 시 통증 또는 작열감",
            "소변 색이 붉거나 혼탁함",
            "옆구리 통증 (신장 부위)",
        ],
    },
    "근골격계": {
        "허리·등": [
            "허리 통증이 엉덩이·다리 뒤쪽으로 내려감",
            "다리가 저리거나 감각이 없어짐",
            "허리를 구부리거나 펼 때 심한 통증",
            "아침에 일어날 때 허리 뻣뻣함",
            "특정 동작 후 악화되는 국소 근육통",
        ],
        "관절·사지": [
            "무릎 관절 통증 및 부종",
            "계단 오르내릴 때 무릎 통증 심화",
            "손·발 관절의 아침 뻣뻣함 (1시간 이상)",
            "관절 통증이 여러 부위로 이동",
            "손목·발목 삠 후 부종 및 통증",
        ],
    },
    "피부": {
        "피부·발진": [
            "한쪽 몸통을 따라 나타나는 띠 모양 발진",
            "발진 전 해당 부위 극심한 신경통",
            "수포(물집)를 동반한 피부 발진",
            "전신 두드러기 (붉고 가려운 팽진)",
            "특정 음식·약물 섭취 후 피부 반응",
            "입술·혀·눈꺼풀 부종 (혈관부종)",
            "얼굴·목·혀가 붓고 호흡 곤란",
        ],
    },
    "정신·신경": {
        "불안·심리": [
            "갑자기 심장이 빠르게 뛰고 숨이 막히는 느낌",
            "죽을 것 같은 극심한 공포감 (예고 없이 시작)",
            "가슴 답답함·손발 저림과 함께 오는 불안",
            "지속적인 우울감 및 무기력증",
            "수면 장애 (잠들기 어렵거나 일찍 깸)",
            "일상 활동에 대한 흥미·의욕 저하",
            "집중력 저하 및 기억력 감퇴",
        ],
    },
}

DISEASE_DB = {
    "뇌졸중 (Stroke)": {
        "major": "머리·목", "sub": "두통·어지럼",
        "symptoms": [
            "갑자기 시작된 극심한 두통",
            "한쪽 얼굴·팔·다리 마비 또는 감각 이상",
            "말이 어눌해지거나 발음 곤란",
            "시야 흐림 또는 한쪽 눈이 안 보임",
            "심한 어지럼증 및 보행 불안",
        ],
        "triage": "RED",
        "dept1": "신경과·응급의학과", "dept2": "신경외과",
        "action": "🚨 즉시 119에 신고하세요. FAST 원칙(Face 얼굴 비뚤어짐 / Arm 팔 힘 빠짐 / Speech 발음 이상 / Time 시간 기록)을 확인하세요. 아무것도 먹이지 마시고 환자를 움직이지 마세요.",
        "description": "뇌혈관이 막히거나 터져 뇌 조직이 손상되는 응급 질환. 골든타임(4.5시간) 내 치료가 결정적입니다.",
    },
    "편두통 (Migraine)": {
        "major": "머리·목", "sub": "두통·어지럼",
        "symptoms": [
            "지속적인 박동성 두통 (한쪽만)",
            "빛·소리에 민감함",
            "구역질·구토 동반 두통",
            "두통 전 시각적 전조 증상 (빛 번쩍임)",
            "심한 어지럼증 및 보행 불안",
        ],
        "triage": "GREEN",
        "dept1": "신경과", "dept2": "가정의학과",
        "action": "어두운 조용한 방에서 휴식하세요. 진통제(이부프로펜 등)가 도움이 될 수 있습니다. 증상이 자주 반복된다면 신경과 전문의 진료를 받으세요.",
        "description": "반복적인 심한 두통 발작을 특징으로 하는 신경학적 질환. 전조 증상이 동반될 수 있습니다.",
    },
    "급성 중이염": {
        "major": "머리·목", "sub": "귀·코·목",
        "symptoms": [
            "귀 통증 및 청력 저하",
            "귀에서 소리가 남 (이명)",
        ],
        "triage": "ORANGE",
        "dept1": "이비인후과", "dept2": "가정의학과",
        "action": "당일 이비인후과 진료를 받으세요. 통증이 심하면 진통제를 복용할 수 있습니다. 고열이나 귀에서 진물·고름이 나오면 즉시 진료받으세요. 임의로 귀를 후비거나 면봉을 깊이 넣지 마세요.",
        "description": "중이에 세균·바이러스 감염이 생겨 통증과 청력 저하를 유발하는 질환. 소아에게 흔하며 방치 시 고막 손상이나 만성화될 수 있습니다.",
    },
    "급성 인두편도염 (감기·인후염)": {
        "major": "머리·목", "sub": "귀·코·목",
        "symptoms": [
            "인후통 (목 따가움·삼킴 어려움)",
            "코막힘 및 콧물",
            "목 부위 림프절 부종",
        ],
        "triage": "GREEN",
        "dept1": "이비인후과", "dept2": "가정의학과",
        "action": "충분한 휴식과 수분 섭취가 중요합니다. 따뜻한 물로 가글하면 증상 완화에 도움이 됩니다. 고열이 3일 이상 지속되거나 삼키기 힘들 정도로 악화되면 진료를 받으세요.",
        "description": "바이러스나 세균에 의해 인두·편도에 염증이 생기는 흔한 상기도 감염. 대부분 대증 치료로 호전됩니다.",
    },
    "급성 심근경색": {
        "major": "가슴·심장", "sub": "흉통·호흡",
        "symptoms": [
            "가슴 중앙의 쥐어짜는 듯한 통증",
            "통증이 왼쪽 팔·어깨·턱으로 퍼짐",
            "식은땀·구역질과 함께 오는 흉통",
            "안정 시에도 지속되는 흉통",
            "심한 기침 및 호흡 곤란",
        ],
        "triage": "RED",
        "dept1": "심장내과·응급의학과", "dept2": "흉부외과",
        "action": "🚨 즉시 119에 신고하세요. 아스피린 300mg을 씹어 먹을 수 있습니다. 환자를 눕히고 옷을 느슨하게 하세요. 혼자 이동하지 마세요.",
        "description": "관상동맥이 막혀 심근이 괴사하는 즉각적인 응급 상태. 골든타임(90분) 내 혈관 재개통이 핵심입니다.",
    },
    "협심증": {
        "major": "가슴·심장", "sub": "흉통·호흡",
        "symptoms": [
            "운동 중 흉통이 나타났다가 쉬면 호전",
            "가슴 중앙의 쥐어짜는 듯한 통증",
            "통증이 왼쪽 팔·어깨·턱으로 퍼짐",
            "심한 기침 및 호흡 곤란",
        ],
        "triage": "ORANGE",
        "dept1": "심장내과", "dept2": "순환기내과",
        "action": "당일 심장내과 진료를 받으세요. 처방된 니트로글리세린이 있다면 설하 투여하세요. 무리한 신체 활동을 피하세요.",
        "description": "관상동맥 협착으로 심근에 혈액 공급이 부족해져 생기는 흉통. 심근경색으로 진행될 수 있어 조기 치료가 중요합니다.",
    },
    "폐렴": {
        "major": "가슴·심장", "sub": "흉통·호흡",
        "symptoms": [
            "발열·기침·가래 동반 흉통",
            "호흡 시 찌르는 듯한 흉통",
        ],
        "triage": "ORANGE",
        "dept1": "호흡기내과", "dept2": "감염내과",
        "action": "당일 내과 진료를 받으세요. 충분한 수분 섭취와 안정이 필요합니다. 호흡 곤란이 심하거나 청색증이 나타나면 즉시 응급실을 방문하세요.",
        "description": "세균, 바이러스, 곰팡이 등에 의한 폐 조직의 감염 및 염증. 노인과 면역 저하자는 중증으로 진행될 위험이 있습니다.",
    },
    "중증 폐렴·호흡부전 (저산소증)": {
        "major": "가슴·심장", "sub": "흉통·호흡",
        "symptoms": [
            "입술·손끝이 파래짐 (청색증)",
            "심한 기침 및 호흡 곤란",
            "발열·기침·가래 동반 흉통",
        ],
        "triage": "RED",
        "dept1": "응급의학과·호흡기내과", "dept2": "중환자의학과",
        "action": "🚨 즉시 119에 신고하세요. 청색증은 혈중 산소 농도가 위험할 정도로 낮다는 신호입니다. 환자를 앉은 자세로 유지하고 즉시 응급실로 이송하세요.",
        "description": "폐 감염이 악화되어 산소 공급이 심각하게 저하된 응급 상태. 패혈증으로 진행될 수 있어 즉각적인 처치가 필요합니다.",
    },
    "부정맥 (심방세동 등)": {
        "major": "가슴·심장", "sub": "두근거림",
        "symptoms": [
            "심장이 빠르게 뛰거나 불규칙하게 뜀",
            "갑자기 쓰러질 것 같은 느낌",
            "흉부 두근거림과 어지럼 동반",
        ],
        "triage": "ORANGE",
        "dept1": "심장내과", "dept2": "응급의학과",
        "action": "당일 심장내과 진료 또는 심전도 검사를 받으세요. 실신하거나 의식을 잃은 경우, 혹은 흉통이 동반되면 즉시 119에 신고하세요. 카페인·음주를 피하세요.",
        "description": "심장 박동이 불규칙하거나 비정상적으로 빨라지는 상태. 뇌졸중·심부전 위험을 높일 수 있어 정밀 검사가 필요합니다.",
    },
    "스트레스성 동성빈맥 (양성 두근거림)": {
        "major": "가슴·심장", "sub": "두근거림",
        "symptoms": [
            "심장이 빠르게 뛰거나 불규칙하게 뜀",
            "흉부 두근거림과 어지럼 동반",
        ],
        "triage": "GREEN",
        "dept1": "가정의학과", "dept2": "심장내과",
        "action": "충분한 휴식과 수면, 카페인·음주·흡연 절제가 도움이 됩니다. 스트레스 관리가 중요합니다. 증상이 반복되거나 불안하다면 심전도 검사를 받아보세요.",
        "description": "긴장, 카페인, 수면부족 등으로 일시적으로 심박수가 빨라지는 상태로, 대부분 심장 자체의 이상은 아닙니다.",
    },
    "급성 충수염 (맹장염)": {
        "major": "배·소화", "sub": "복통·소화",
        "symptoms": [
            "배꼽 주변 통증이 오른쪽 아래로 이동",
            "오른쪽 아랫배를 누르면 심한 통증",
            "발열과 함께 오는 복통",
            "오심(메스꺼움)·구토",
        ],
        "triage": "RED",
        "dept1": "외과·응급의학과", "dept2": "소화기내과",
        "action": "🚨 즉시 응급실을 방문하세요. 진통제나 음식을 임의로 드시지 마세요. 충수 파열 전 수술이 필수적입니다.",
        "description": "충수에 염증이 생겨 복통과 발열을 유발하는 외과적 응급 질환. 방치 시 파열되어 복막염으로 진행될 수 있습니다.",
    },
    "급성 위염": {
        "major": "배·소화", "sub": "복통·소화",
        "symptoms": [
            "명치 통증 (식후 악화)",
            "속쓰림·트림·소화불량",
            "오심(메스꺼움)·구토",
        ],
        "triage": "GREEN",
        "dept1": "소화기내과", "dept2": "가정의학과",
        "action": "자극적인 음식, 음주, 진통제 복용을 피하세요. 제산제가 증상 완화에 도움이 됩니다. 증상이 1주일 이상 지속되면 내시경 검사를 받으세요.",
        "description": "위 점막에 급성 염증이 생긴 상태. 과식, 음주, 스트레스, 약물 등이 원인이 될 수 있습니다.",
    },
    "과민성 대장 증후군 (IBS)": {
        "major": "배·소화", "sub": "복통·소화",
        "symptoms": [
            "설사·변비 반복 및 복부 팽만",
            "명치 통증 (식후 악화)",
            "속쓰림·트림·소화불량",
        ],
        "triage": "GREEN",
        "dept1": "소화기내과", "dept2": "가정의학과",
        "action": "스트레스 관리와 규칙적인 식사가 중요합니다. 고지방·고섬유 식품을 피하고 소량씩 자주 드세요. 증상이 지속되면 소화기내과 진료를 받으세요.",
        "description": "기질적 이상 없이 복통, 복부 불편감과 함께 배변 습관이 변하는 기능성 장 질환입니다.",
    },
    "소화관 출혈 (위·장 출혈)": {
        "major": "배·소화", "sub": "복통·소화",
        "symptoms": [
            "혈변 또는 검은 변",
            "오심(메스꺼움)·구토",
            "명치 통증 (식후 악화)",
        ],
        "triage": "RED",
        "dept1": "소화기내과·응급의학과", "dept2": "외과",
        "action": "🚨 즉시 응급실을 방문하세요. 혈변이나 검은 변은 위장관 출혈의 신호일 수 있습니다. 어지럽거나 의식이 흐려지면 즉시 119에 신고하세요. 음식 섭취를 중단하세요.",
        "description": "위, 식도, 장 등 소화관 어딘가에서 출혈이 발생한 응급 상태. 빈혈과 쇼크로 진행될 수 있어 신속한 원인 확인이 필요합니다.",
    },
    "급성 방광염 (요로감염)": {
        "major": "배·소화", "sub": "비뇨·생식",
        "symptoms": [
            "배뇨 시 통증 또는 작열감",
            "소변 색이 붉거나 혼탁함",
        ],
        "triage": "ORANGE",
        "dept1": "비뇨의학과", "dept2": "가정의학과",
        "action": "당일 비뇨의학과 진료를 받아 항생제 처방을 받으세요. 수분을 충분히 섭취하세요. 발열이나 옆구리 통증이 동반되면 신우신염 가능성이 있어 즉시 진료받으세요.",
        "description": "방광에 세균이 감염되어 배뇨통과 빈뇨를 유발하는 흔한 비뇨기 질환. 여성에게 더 흔하며 적절한 항생제 치료가 필요합니다.",
    },
    "요로결석·신우신염": {
        "major": "배·소화", "sub": "비뇨·생식",
        "symptoms": [
            "옆구리 통증 (신장 부위)",
            "소변 색이 붉거나 혼탁함",
            "배뇨 시 통증 또는 작열감",
        ],
        "triage": "ORANGE",
        "dept1": "비뇨의학과", "dept2": "응급의학과",
        "action": "당일 비뇨의학과 또는 응급실 진료를 받으세요. 통증이 매우 심하거나 고열·오한이 동반되면 즉시 응급실을 방문하세요. 충분한 수분 섭취가 도움이 됩니다.",
        "description": "신장이나 요관에 결석이 생기거나 신장에 염증이 생겨 옆구리 통증을 유발하는 질환. 고열 동반 시 신속한 처치가 필요합니다.",
    },
    "허리 디스크 (요추 추간판 탈출증)": {
        "major": "근골격계", "sub": "허리·등",
        "symptoms": [
            "허리 통증이 엉덩이·다리 뒤쪽으로 내려감",
            "다리가 저리거나 감각이 없어짐",
            "허리를 구부리거나 펼 때 심한 통증",
        ],
        "triage": "ORANGE",
        "dept1": "정형외과", "dept2": "신경외과",
        "action": "안정을 취하되 완전한 침상 안정은 피하세요. 온찜질 및 진통소염제가 도움이 됩니다. 대소변 장애나 발 마비가 나타나면 즉시 응급실을 방문하세요.",
        "description": "척추 사이 디스크가 탈출되어 신경을 압박, 허리와 다리로 이어지는 방사통을 유발하는 질환입니다.",
    },
    "근막통증 증후군 (근육통)": {
        "major": "근골격계", "sub": "허리·등",
        "symptoms": [
            "특정 동작 후 악화되는 국소 근육통",
            "아침에 일어날 때 허리 뻣뻣함",
            "허리를 구부리거나 펼 때 심한 통증",
        ],
        "triage": "GREEN",
        "dept1": "정형외과", "dept2": "재활의학과",
        "action": "충분한 휴식과 스트레칭이 도움이 됩니다. 온열 치료나 마사지가 효과적입니다. 2주 이상 지속되면 전문의 진료를 받으세요.",
        "description": "근육과 근막에 통증 유발점이 생겨 국소 통증과 방사통을 유발하는 근골격계 질환입니다.",
    },
    "무릎 관절염": {
        "major": "근골격계", "sub": "관절·사지",
        "symptoms": [
            "무릎 관절 통증 및 부종",
            "계단 오르내릴 때 무릎 통증 심화",
        ],
        "triage": "GREEN",
        "dept1": "정형외과", "dept2": "류마티스내과",
        "action": "체중 관리와 무릎 부담을 줄이는 운동(수영, 자전거)을 권장합니다. 진통소염제가 단기간 도움이 됩니다. 정형외과에서 X-ray 검사를 받으세요.",
        "description": "무릎 연골이 닳아 관절에 염증과 통증이 생기는 퇴행성 관절 질환입니다.",
    },
    "류마티스 관절염": {
        "major": "근골격계", "sub": "관절·사지",
        "symptoms": [
            "손·발 관절의 아침 뻣뻣함 (1시간 이상)",
            "관절 통증이 여러 부위로 이동",
            "무릎 관절 통증 및 부종",
        ],
        "triage": "ORANGE",
        "dept1": "류마티스내과", "dept2": "정형외과",
        "action": "당일 또는 빠른 시일 내 류마티스내과 진료를 받아 혈액검사를 받으세요. 조기 진단과 치료가 관절 변형을 예방하는 데 중요합니다. 무리한 관절 사용을 피하세요.",
        "description": "면역체계 이상으로 여러 관절에 만성 염증이 생기는 자가면역질환. 방치 시 관절 변형으로 이어질 수 있어 조기 치료가 중요합니다.",
    },
    "손목·발목 염좌": {
        "major": "근골격계", "sub": "관절·사지",
        "symptoms": [
            "손목·발목 삠 후 부종 및 통증",
            "계단 오르내릴 때 무릎 통증 심화",
        ],
        "triage": "GREEN",
        "dept1": "정형외과", "dept2": "재활의학과",
        "action": "RICE 요법(휴식·냉찜질·압박·거상)을 시행하세요. 부기가 심하거나 체중을 싣기 힘들면 골절 감별을 위해 X-ray 검사를 받으세요. 2~3일간 무리한 사용을 피하세요.",
        "description": "관절을 지탱하는 인대가 늘어나거나 손상된 상태. 대부분 보존적 치료로 회복되나 골절 동반 여부 확인이 필요합니다.",
    },
    "대상포진": {
        "major": "피부", "sub": "피부·발진",
        "symptoms": [
            "한쪽 몸통을 따라 나타나는 띠 모양 발진",
            "발진 전 해당 부위 극심한 신경통",
            "수포(물집)를 동반한 피부 발진",
        ],
        "triage": "ORANGE",
        "dept1": "피부과", "dept2": "내과",
        "action": "발진 발생 72시간 내 항바이러스제 복용이 효과적입니다. 당일 피부과 진료를 받으세요. 수포를 터뜨리지 마세요.",
        "description": "수두-대상포진 바이러스의 재활성화로 한쪽 신경절을 따라 수포성 발진과 심한 신경통이 생기는 질환입니다.",
    },
    "두드러기 (Urticaria)": {
        "major": "피부", "sub": "피부·발진",
        "symptoms": [
            "전신 두드러기 (붉고 가려운 팽진)",
            "특정 음식·약물 섭취 후 피부 반응",
        ],
        "triage": "GREEN",
        "dept1": "피부과", "dept2": "알레르기내과",
        "action": "항히스타민제가 즉각적인 완화에 도움이 됩니다. 원인 물질 접촉을 피하세요. 호흡 곤란이나 얼굴 부종이 심하면 즉시 응급실을 방문하세요(아나필락시스 가능성).",
        "description": "피부에 붉고 가려운 팽진이 갑자기 나타나는 알레르기 반응. 원인이 다양하며 대부분 수 시간 내 호전됩니다.",
    },
    "아나필락시스 (전신 알레르기 응급)": {
        "major": "피부", "sub": "피부·발진",
        "symptoms": [
            "얼굴·목·혀가 붓고 호흡 곤란",
            "입술·혀·눈꺼풀 부종 (혈관부종)",
            "전신 두드러기 (붉고 가려운 팽진)",
        ],
        "triage": "RED",
        "dept1": "응급의학과·알레르기내과", "dept2": "이비인후과",
        "action": "🚨 즉시 119에 신고하세요. 에피펜(자가주사 에피네프린)이 있다면 즉시 투여하세요. 호흡 곤란이 진행되면 기도가 막힐 수 있는 매우 위급한 상태입니다.",
        "description": "특정 음식·약물·곤충 등에 대한 전신 알레르기 반응으로 기도가 부어 막힐 수 있는 생명을 위협하는 응급 질환입니다.",
    },
    "공황장애": {
        "major": "정신·신경", "sub": "불안·심리",
        "symptoms": [
            "갑자기 심장이 빠르게 뛰고 숨이 막히는 느낌",
            "죽을 것 같은 극심한 공포감 (예고 없이 시작)",
            "가슴 답답함·손발 저림과 함께 오는 불안",
        ],
        "triage": "ORANGE",
        "dept1": "정신건강의학과", "dept2": "심장내과 (심장 질환 감별)",
        "action": "복식호흡(4초 들이쉬기 – 4초 참기 – 6초 내쉬기)을 시도하세요. 공황 발작은 보통 10~20분 내 저절로 가라앉습니다. 정신건강의학과 진료를 통해 인지행동치료(CBT)를 받으세요.",
        "description": "예고 없이 극심한 공포감과 신체 증상이 반복적으로 나타나는 불안 장애. 심장 질환과 감별이 필요합니다.",
    },
    "우울증 (주요우울장애)": {
        "major": "정신·신경", "sub": "불안·심리",
        "symptoms": [
            "지속적인 우울감 및 무기력증",
            "수면 장애 (잠들기 어렵거나 일찍 깸)",
            "일상 활동에 대한 흥미·의욕 저하",
            "집중력 저하 및 기억력 감퇴",
        ],
        "triage": "GREEN",
        "dept1": "정신건강의학과", "dept2": "가정의학과",
        "action": "혼자 견디지 마세요. 정신건강 위기상담 전화 1577-0199(24시간)로 연락하거나, 정신건강의학과 진료를 받으세요. 규칙적인 생활과 운동이 증상 완화에 도움이 됩니다.",
        "description": "2주 이상 지속되는 우울감, 무기력, 흥미 상실이 핵심 증상인 정신 건강 질환. 적절한 치료로 회복이 가능합니다.",
    },
}

TRIAGE_INFO = {
    "RED":    {"label": "🔴 Level 1 — 위급 (RED)",    "cls": "triage-red",    "desc": "즉시 119 신고 또는 응급실 방문이 필요합니다."},
    "ORANGE": {"label": "🟠 Level 2 — 긴급 (ORANGE)", "cls": "triage-orange", "desc": "당일 또는 익일 내 진료를 받으시기 바랍니다."},
    "GREEN":  {"label": "🟢 Level 3 — 비응급 (GREEN)", "cls": "triage-green",  "desc": "일반 외래 진료를 통해 정확한 진단을 받으세요."},
}

NONE_OPTION = "⛔ 제시된 항목 중 내 증상이 없음"


# ──────────────────────────────────────────────────────────────────────────────
# [섹션 3] 추론 엔진 함수
# ──────────────────────────────────────────────────────────────────────────────

def get_sub_areas(major):
    return list(SYMPTOM_TREE.get(major, {}).keys())

def get_symptoms(major, sub):
    return SYMPTOM_TREE.get(major, {}).get(sub, [])

def match_diseases(selected_symptoms, major, sub):
    candidates = []
    selected_set = set(selected_symptoms)
    for disease_name, info in DISEASE_DB.items():
        if info["major"] != major or info["sub"] != sub:
            continue
        disease_symptoms = set(info["symptoms"])
        matched = selected_set & disease_symptoms
        score = len(matched)
        if score > 0:
            candidates.append({
                "name": disease_name,
                "score": score,
                "matched": list(matched),
                "total": len(disease_symptoms),
                **info,
            })
    candidates.sort(key=lambda x: x["score"], reverse=True)
    return candidates[:3]


# ──────────────────────────────────────────────────────────────────────────────
# [섹션 4] Sidebar UI
# ──────────────────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("## 🌍 SDG-3 Guard")
    st.markdown("---")
    st.markdown("""
    <div style="background:linear-gradient(135deg,#0d6efd,#198754);
                color:white;border-radius:12px;padding:16px;margin-bottom:16px;">
        <div style="font-size:1.8rem;text-align:center;">🎯</div>
        <div style="font-weight:800;font-size:1.0rem;text-align:center;">UN SDG 목표 3번</div>
        <div style="font-size:0.85rem;text-align:center;opacity:0.9;">
            건강과 웰빙<br>Good Health & Well-being
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📋 사용 방법")
    st.markdown("""
**STEP 1.** 증상이 있는 **대부위**를 선택하세요.

**STEP 2.** 해당하는 **상세 부위**를 선택하세요.

**STEP 3.** 현재 경험 중인 **세부 증상**을 모두 선택하세요.

**MODULE 2.** 제시된 **후보 질환**을 확인하세요.

**결과 확인:** 응급도(Triage)와 추천 진료과를 확인하세요.
    """)
    st.markdown("---")
    st.markdown("### ⚙️ 데이터셋 현황")
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("질환 수", f"{len(DISEASE_DB)}개")
        st.metric("대부위", f"{len(SYMPTOM_TREE)}개")
    with col_b:
        sub_count = sum(len(v) for v in SYMPTOM_TREE.values())
        symptom_count = sum(len(s) for sub in SYMPTOM_TREE.values() for s in sub.values())
        st.metric("상세부위", f"{sub_count}개")
        st.metric("증상 항목", f"{symptom_count}+개")
    st.markdown("---")
    st.markdown("""
    <div style="background:#fff3cd;border-radius:8px;padding:12px;font-size:0.78rem;color:#7c4400;">
        <strong>⚠️ 법적 면책 고지</strong><br>
        본 시스템은 참고용 안내 도구이며,<br>
        의료법상 의학적 진단이 아닙니다.<br>
        최종 판단은 반드시 전문 의료인에게<br>
        받으시기 바랍니다.
    </div>
    """, unsafe_allow_html=True)
    st.markdown("")
    if st.button("🔄 처음으로 돌아가기", use_container_width=True):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()


# ──────────────────────────────────────────────────────────────────────────────
# [섹션 5] Main UI
# ──────────────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="banner">
    <h1>🏥 SDG-3 Guard | 메디컬 내비게이션</h1>
    <p>증상 기반 응급도 분류 및 진료과 안내 전문가 시스템 &nbsp;|&nbsp;
       연계: UN 지속가능발전목표(SDG) 3번 — 건강과 웰빙</p>
</div>
""", unsafe_allow_html=True)

# session_state 초기화
for key, val in [("step", 1), ("major", None), ("sub", None),
                 ("selected_symptoms", []), ("final_disease", None),
                 ("safety_triggered", False)]:
    if key not in st.session_state:
        st.session_state[key] = val


def render_safety_alert():
    st.markdown("""
    <div class="safety-alert">
        <h2>⚠️ 안전 안내문 (Safety Alert)</h2>
        <p><strong>이 AI 시스템은 귀하의 증상을 정확히 분류할 수 없습니다.</strong></p>
        <p>본 전문가 시스템의 지식 기반에 포함되지 않은 증상이거나,
        AI의 데이터 한계로 인해 적절한 판단을 내릴 수 없는 상황입니다.<br>
        <strong>억지 추론은 오진으로 이어질 수 있으므로, 즉시 분석을 중단합니다.</strong></p>
        <hr style="border-color:#ffc107;margin:16px 0;">
        <p><strong>📌 권고 사항</strong></p>
        <ul>
            <li>즉시 가까운 <strong>의료기관</strong>을 방문하여 전문 의료인의 진찰을 받으세요.</li>
            <li>증상이 갑자기 악화되거나 의식 저하, 호흡 곤란이 있다면 <strong>즉시 119에 신고</strong>하세요.</li>
            <li>정신건강 위기 상담이 필요하다면 <strong>1577-0199 (24시간)</strong>로 연락하세요.</li>
        </ul>
        <hr style="border-color:#ffc107;margin:16px 0;">
        <p style="font-size:0.88rem;"><em>
        📖 [AI 윤리 설계] 본 시스템은 'Graceful Degradation' 전략을 채택합니다.
        AI가 판단할 수 없는 상황에서 억지 결론을 내리는 것보다,
        솔직하게 한계를 인정하고 전문가에게 연결하는 것이 더 안전하고 윤리적입니다.
        </em></p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("🔄 처음부터 다시 시작하기", use_container_width=True, type="primary"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()


# Safety Alert 활성화 시 전면 출력 후 중단
if st.session_state.safety_triggered:
    render_safety_alert()
    st.stop()


# ── STEP 1: 대부위 선택 ──────────────────────────────────────────────────────
st.markdown("""
<div class="step-title">
    <span class="step-badge">1</span>증상이 있는 신체 대부위를 선택하세요
</div>
""", unsafe_allow_html=True)

major_icons = {"머리·목": "🧠", "가슴·심장": "❤️", "배·소화": "🫁",
               "근골격계": "🦴", "피부": "🩹", "정신·신경": "🧘"}
cols_major = st.columns(3)
for i, opt in enumerate(SYMPTOM_TREE.keys()):
    with cols_major[i % 3]:
        is_sel = (st.session_state.major == opt)
        if st.button(f"{major_icons.get(opt,'')} {opt}", key=f"major_{opt}",
                     use_container_width=True, type="primary" if is_sel else "secondary"):
            st.session_state.major = opt
            st.session_state.sub = None
            st.session_state.selected_symptoms = []
            st.session_state.final_disease = None
            st.session_state.step = 2
            st.rerun()

if st.session_state.major:
    st.success(f"✅ 선택됨: **{major_icons.get(st.session_state.major,'')} {st.session_state.major}**")

st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)


# ── STEP 2: 상세 부위 선택 ──────────────────────────────────────────────────
if st.session_state.step >= 2 and st.session_state.major:
    st.markdown("""
    <div class="step-title">
        <span class="step-badge">2</span>더 구체적인 상세 부위를 선택하세요
    </div>
    """, unsafe_allow_html=True)

    sub_areas = get_sub_areas(st.session_state.major) + [NONE_OPTION]
    cols_sub = st.columns(min(len(sub_areas), 3))
    for i, opt in enumerate(sub_areas):
        with cols_sub[i % len(cols_sub)]:
            is_none = (opt == NONE_OPTION)
            is_sel = (st.session_state.sub == opt)
            label = f"⛔ {opt}" if is_none else f"📍 {opt}"
            if st.button(label, key=f"sub_{opt}", use_container_width=True,
                         type="primary" if is_sel else "secondary"):
                if is_none:
                    st.session_state.safety_triggered = True
                    st.rerun()
                else:
                    st.session_state.sub = opt
                    st.session_state.selected_symptoms = []
                    st.session_state.final_disease = None
                    st.session_state.step = 3
                    st.rerun()

    if st.session_state.sub and st.session_state.sub != NONE_OPTION:
        st.success(f"✅ 선택됨: **📍 {st.session_state.sub}**")
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)


# ── STEP 3: 세부 증상 다중 선택 ─────────────────────────────────────────────
if (st.session_state.step >= 3 and st.session_state.major
        and st.session_state.sub and st.session_state.sub != NONE_OPTION):

    st.markdown("""
    <div class="step-title">
        <span class="step-badge">3</span>현재 경험 중인 증상을 모두 선택하세요 (복수 선택 가능)
    </div>
    """, unsafe_allow_html=True)

    symptom_list = get_symptoms(st.session_state.major, st.session_state.sub)
    selected = []
    col1, col2 = st.columns(2)
    for i, symptom in enumerate(symptom_list):
        with (col1 if i % 2 == 0 else col2):
            if st.checkbox(symptom, key=f"sym_{symptom}"):
                selected.append(symptom)

    st.markdown("---")
    if st.checkbox(f"⛔ **{NONE_OPTION}**", key="sym_none"):
        st.session_state.safety_triggered = True
        st.rerun()

    st.session_state.selected_symptoms = selected
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        analyze_btn = st.button("🔍 증상 분석 시작하기", use_container_width=True,
                                type="primary", disabled=(len(selected) == 0))
        if len(selected) == 0:
            st.caption("⬆️ 증상을 하나 이상 선택해야 분석을 시작할 수 있습니다.")
    if analyze_btn and len(selected) > 0:
        st.session_state.step = 4
        st.rerun()
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)


# ── MODULE 2: 후보 질환 매칭 ────────────────────────────────────────────────
if st.session_state.step >= 4 and st.session_state.selected_symptoms:
    st.markdown("""
    <div class="step-title">
        <span class="step-badge" style="background:#6f42c1;">M2</span>
        후보 질환 분석 결과 — 가장 유사한 질환을 확인하세요
    </div>
    """, unsafe_allow_html=True)

    tags_html = " ".join([f'<span class="symptom-tag">✓ {s}</span>'
                          for s in st.session_state.selected_symptoms])
    st.markdown("**📋 선택하신 증상:**")
    st.markdown(f'<div style="margin-bottom:16px;">{tags_html}</div>', unsafe_allow_html=True)

    candidates = match_diseases(st.session_state.selected_symptoms,
                                st.session_state.major, st.session_state.sub)

    if not candidates:
        st.warning("🔍 입력하신 증상과 일치하는 질환을 찾지 못했습니다.")
        st.markdown("""
        <div class="safety-alert">
            <h2>⚠️ 안전 안내문</h2>
            <p>증상 조합이 지식 기반에 포함되지 않습니다.<br>
            즉시 가까운 의료기관을 방문하거나 응급 시 119에 신고하세요.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.info("아래 후보 질환 중 귀하의 상태와 가장 유사한 질환을 선택한 후 '최종 결과 확인' 버튼을 누르세요.")
        candidate_names = [c["name"] for c in candidates]

        for c in candidates:
            match_pct = int(c["score"] / max(c["total"], 1) * 100)
            matched_str = ", ".join(c["matched"])
            triage_emoji = {"RED": "🔴", "ORANGE": "🟠", "GREEN": "🟢"}.get(c["triage"], "⚪")
            st.markdown(f"""
            <div class="disease-card">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <span style="font-size:1.1rem;font-weight:800;color:#1a3a5c;">
                        {triage_emoji} {c['name']}
                    </span>
                    <span style="background:#e9ecef;border-radius:20px;padding:4px 12px;
                                 font-size:0.85rem;font-weight:600;color:#495057;">
                        증상 일치율 {match_pct}%
                    </span>
                </div>
                <div style="font-size:0.88rem;color:#6c757d;margin-top:6px;">{c['description']}</div>
                <div style="font-size:0.82rem;color:#0d6efd;margin-top:6px;">
                    <strong>매칭 증상:</strong> {matched_str}
                </div>
            </div>
            """, unsafe_allow_html=True)

        selected_disease = st.radio("최종 질환을 선택하세요:", options=candidate_names,
                                    index=0, key="disease_radio")
        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2, c3 = st.columns([1, 2, 1])
        with c2:
            if st.button("✅ 최종 결과 확인하기", use_container_width=True, type="primary"):
                st.session_state.final_disease = selected_disease
                st.session_state.step = 5
                st.rerun()
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)


# ── MODULE 3 + 4: Triage 결과 + 진료과 카드 ────────────────────────────────
if st.session_state.step >= 5 and st.session_state.final_disease:
    disease_info = DISEASE_DB.get(st.session_state.final_disease)
    if not disease_info:
        st.error("질환 정보를 찾을 수 없습니다.")
        st.stop()

    triage_level = disease_info["triage"]
    triage = TRIAGE_INFO[triage_level]

    # MODULE 3: Triage 출력
    st.markdown("""
    <div class="step-title">
        <span class="step-badge" style="background:#dc3545;">M3</span>
        응급도 분류 (Triage) 결과
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="{triage['cls']}">{triage['label']}</div>
    <div style="text-align:center;font-size:1.05rem;color:#495057;margin:12px 0 24px;">
        {triage['desc']}
    </div>
    """, unsafe_allow_html=True)

    if triage_level == "RED":
        st.error("🚨 **즉각적인 응급 처치가 필요합니다.** 지금 즉시 119에 신고하거나 응급실을 방문하세요. 혼자 이동하지 마세요.")

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # MODULE 4: 진료과 카드
    st.markdown("""
    <div class="step-title">
        <span class="step-badge" style="background:#198754;">M4</span>
        추천 진료과 안내
    </div>
    """, unsafe_allow_html=True)

    col_dept1, col_dept2 = st.columns(2)
    with col_dept1:
        st.markdown(f"""
        <div class="dept-card">
            <div class="dept-label">🥇 1순위 추천 진료과</div>
            <div class="dept-name">{disease_info['dept1']}</div>
            <div style="font-size:0.85rem;color:#6c757d;">현재 증상에 가장 적합한 전문 진료과입니다.</div>
        </div>
        """, unsafe_allow_html=True)
    with col_dept2:
        st.markdown(f"""
        <div class="dept-card-2">
            <div class="dept-label">🥈 2순위 추천 진료과</div>
            <div class="dept-name">{disease_info['dept2']}</div>
            <div style="font-size:0.85rem;color:#6c757d;">1순위 방문이 어려울 경우 대안 진료과입니다.</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class="action-box">
        <div style="font-weight:800;font-size:1.05rem;color:#1a3a5c;margin-bottom:10px;">
            📌 응급 행동 요령 — <em>{st.session_state.final_disease}</em>
        </div>
        <div style="font-size:0.97rem;color:#343a40;line-height:1.8;">
            {disease_info['action']}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    with st.expander("📊 진단 결과 전체 요약 보기"):
        st.markdown(f"**추정 질환:** {st.session_state.final_disease}")
        st.markdown(f"**응급도:** {triage['label']}")
        st.markdown(f"**1순위 진료과:** {disease_info['dept1']}")
        st.markdown(f"**2순위 진료과:** {disease_info['dept2']}")
        st.markdown("**선택한 증상:**")
        for sym in st.session_state.selected_symptoms:
            st.markdown(f"  - {sym}")
        st.markdown(f"**질환 설명:** {disease_info['description']}")

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    st.markdown("""
    <div class="disclaimer">
        ⚠️ <strong>[면책 고지 | Disclaimer]</strong><br>
        본 SDG-3 Guard 시스템은 <strong>교육 및 참고용 안내 도구</strong>이며,
        의료법상 의학적 진단 행위에 해당하지 않습니다.
        제공되는 정보는 일반적인 의학 지식에 기반한 것으로, 개인의 구체적인 의료 상태를
        진단하거나 치료 방침을 결정하지 않습니다.
        본 결과는 <strong>반드시 면허를 가진 의료인의 최종 판단으로 대체</strong>되어야 합니다.
        응급 상황에서는 즉시 119에 신고하거나 응급실을 방문하시기 바랍니다.<br><br>
        📖 본 시스템은 UN SDG 3번(건강과 웰빙) 목표 달성을 위한 AI 기술 활용 사례로
        제작된 수행평가 결과물입니다.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("🔄 새로운 증상으로 다시 분석하기",
                     use_container_width=True, type="secondary"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
