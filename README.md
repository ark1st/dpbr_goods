# 단풍바람 굿즈 제작

현재 선택은 **3T / A3 420×297mm / 100% 실척 / 시험편 없음**입니다.

- **main**: 마스코트·로고·Len·키링 편집 소스, 현재 A3 생성·검사 코드.
- **output_len**: 현재 A3 제작 파일, 시안, ZIP과 검사 기록.
- **raw**: 이전 브랜치 전체, 구버전·사용 중지 시안·중복 원본의 보관본. 제작용이 아닙니다.

## 현재 출력

1. [혼합 A3 1 · 추가 이미지·새튀·카데나 판2개 · 41조각](https://github.com/ark1st/dpbr_goods/tree/output_len/output/a3_release/02_extra_sheet/3T/sheet_01)
2. [혼합 A3 2 · Len 일반·DOT·튀잉·카데나 나머지3개 · 15조각](https://github.com/ark1st/dpbr_goods/tree/output_len/output/a3_release/05_len/3T/sheet_01)

확정분은 **A3 최소2장 / 56조각**입니다. 세 제작 그룹의 조각을 두 시트에 섞었습니다. 단팽이1개·단풍바람 로고 키링2개는 제외했고 줄줄이 키링8개는 모두 포함합니다.
Python으로 실제 칼선의 회전·이동·충돌·3mm 간격을 검사했습니다. 구멍을 제외한 조각 면적이 A3 한 장보다 크고 두 장 배치가 성립하므로 최소 장수는2장입니다. 상세 수치는 출력의 `A3_VALIDATION.json`에 있습니다.
Len은 공통 받침·배경 한 세트에 일반·DOT 캐릭터를 교체합니다. 일반76mm, 도트50mm로 수정했으며 도트 돌기를 발 아래로 옮겼습니다. 공통 받침275×60mm·18.8×3mm 홈을 유지하고, 도트 돌기는18mm 폭·2.6mm 깊이로 새로 만들었습니다.

별도 선택안: [새 Len PAD · 7조각 / A3 1장](https://github.com/ark1st/dpbr_goods/tree/output_len/output/a3_release/06_len_pad/3T/sheet_01)과 [Len ORIGIN · 7조각 / A3 1장](https://github.com/ark1st/dpbr_goods/tree/output_len/output/a3_release/07_len_origin/3T/sheet_01)입니다.
이 둘까지 출력하면4장·70조각입니다. Len PAD의 받침은280×71.2235mm, ORIGIN의 받침도280×71.2235mm(홈8개)로 기존 Len과 치수가 다릅니다. ORIGIN V14은 소유자의 요청("조금만 오른쪽은 문제 없지 않아?"에 "ㅇㅇ" · "그리고 문을 모든 에셋의 앞으로 끌고 나와")대로, V13(뱀·렌 문 인쇄 한계까지 우측 이동)에서 맨 앞 두 캐릭터를 2.0mm 더 오른쪽으로 함께 밀고(V10 기준 도합 9.0mm; 뱀 x 124.0·렌 x 179.0, 두 홈만 받침에서 같이 이동하고 판 모양·크기·자세는 그대로) 두 격자 문을 받침 홈 규칙이 허용하는 최전면 행 11로 끌어내 모든 판 앞에 세운 세트입니다. 렌 홈은 행 12→17로 재배치해 문 판 뒷면과 렌 판 앞면 사이 5T 1.0mm·3T 3.0mm 물리 여유(0.4mm hard check)를 두었고, 문이 렌 앞에 서므로 렌 인쇄 오른쪽 끝(210.5mm)이 오른문 인쇄(208.5mm)를 2.0mm 지나 그 뒤로 들어가는 것은 의도된 가림입니다(겹침 7.62mm² 측정·기록): 정면 잉크 규칙 대신 깊이 스택 물리 규칙(앞뷰에서 겹치는 모든 판 쌍 0.4mm 이상 깊이 여유, hard check)이 간섭을 검증합니다. 문 판(89.57mm)·한 조각 나무(93mm, 캐릭터들 뒤 행 52.5, 뒷판 홈 행 58)·달·받침(280×71.22mm 그대로)·테두리 1.0mm는 V13 그대로이고, 이동은 나무 여유만 넓힙니다(뱀 뒤 겹침 1075mm², 렌 뒤 103mm², 왼쪽 문 모서리 뒤 39mm²; 모두 측정·기록). 떨어진 꽃송이는 2.75mm 투명 연결재로 붙이고 좁은 틈은 뒷판 색으로 인쇄합니다. 뒷판은 하늘·파도를 문 자리로 이어 붙였고, 렌은 V6처럼 잘라내지 않고 통째로 받침에 앉으며 문·달·나무·받침·테두리 1.0mm는 V13 그대로입니다(V3·V4·V5·V7·V8·V9·V10·V11·V12·V13는 출시 전 대체).
[전체 출력 안내·시안·ZIP](https://github.com/ark1st/dpbr_goods/tree/output_len/output) · [보관본](https://github.com/ark1st/dpbr_goods/tree/raw)
5T는 별도 대안입니다. 현재3T와 둘 다 출력하지 않습니다. 카데나는5T용이 아닙니다.

## 재생성

Python3.11 이상과 설치된 VectorCraft CLI가 필요합니다. CLI가 PATH에 없다면 `VECTORCRAFT_CLI`에 실행 파일 경로를 지정합니다.

```sh
git fetch origin raw
python -m pip install -r requirements.txt
python scripts/build_a3_release.py
python scripts/package_a3_release.py
python -m unittest discover -s tests
python scripts/verify_release.py
```

공유 중간 파일을 사용하므로 생성 명령은 순서대로 실행합니다. 부분 생성은 `--only 02_extra`, `--only 05_len`, `--only 06_len_pad`, `--only 07_len_origin`입니다. 카데나는 앞의 두3T 시트에 포함되어 독립 출력하지 않습니다.
`configs/a3_placements.json`의 검토한 좌표로 같은 배치를 재현합니다. 고정 커밋·SHA-256의 입력은 `tmp/source_cache/`로 복원합니다. 구버전 폴더를 output에 다시 만들지 않습니다.
가람·단팽이·심벌 SVG는 `python scripts/export_art_masters.py`로 재생성합니다.

## 검사와 보존

[칼선 규칙](docs/laser-cut-quality.md) · [A3 규격과 원본](docs/a3-release.md) · [저장소 정리 기록](docs/repository-cleanup.md)

모든 현재 SVG·AI·PDF·VectorCraft 칼선, 인쇄 PDF/PNG, ZIP 구성과 해시를 검사합니다.
보호 대상 외부30조각의 원본은 수정하지 않고 수치상 특이사항을 따로 기록합니다.
미등록 출력·퇴역 파일·시험편이 현재 목록에 들어오면 검사를 실패시킵니다.
실물 재단·끼움·커프·인쇄 정합은 소프트웨어 검사만으로 검증되지 않습니다.

[마스코트·로고 소스](assets/README.md) · [제공 원본 보존](assets/external/README.md)

캐릭터·로고 권리는 원저작자에게 있습니다. 별도의 공개 라이선스를 부여하지 않았습니다.
