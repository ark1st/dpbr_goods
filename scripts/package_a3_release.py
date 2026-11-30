"""Package only registered A3 plates; never recreate retired output folders."""
from pathlib import Path
import json,zipfile,shutil
from source_cache import source_path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output';BASE=OUT/'a3_release'

def write(p,text):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8',newline='\n')

def main():
    cfg=json.loads((ROOT/'configs/a3_release.json').read_text(encoding='utf-8'))
    m=json.loads((BASE/'manifest.json').read_text(encoding='utf-8'))
    assert set(m['groups'])==set(cfg['current_groups'])
    m.update(revision=cfg['revision'],selected_thickness='3T',optional_groups=cfg['optional_groups'],test_pieces_included=False)
    write(BASE/'manifest.json',json.dumps(m,ensure_ascii=False,indent=2)+'\n')
    rev=cfg['len_origin_revision'];origin_parts=rev['pieces'];origin_slots=rev['slots']
    origin_preview=rev['preview']
    srev=cfg['sooplin_revision'];sooplin_parts=srev['pieces'];sooplin_slots=srev['slots']
    sooplin_preview=srev['preview'];total_with_optional=56+7+origin_parts+sooplin_parts
    comp=rev['composition'];ch=comp['character'];sn=comp['snake'];tr=comp['tree_piece'];bd=comp['backdrop'];dl,dr=comp['doors'];seat=ch;feet=seat['feet_and_sword_runs_at_the_base_line'];riser=seat['clear_riser_mm']
    tb=tr['ink_box_in_scene_mm'];cb=tr['plate_cut_bounds_in_scene_mm'];triser=next(iter(tr['bud_guard_riser'].values()));md=bd['moon_disc'];clr=comp['tree_piece_clearance_mm'];hm=comp['height_match'];ov=clr['front_view_overlap_with_other_rows']
    origin_composition=(f"{rev['product'].split()[-1]} 구도(V13까지 문 인쇄 한계로 밀고, V14에서 문을 모든 판 앞으로 이동하며, V15에서 문을 4.0mm 위로 올린 눈높이 보정, V16에서 나무 줄기를 왼문에 거의 붙이듯 당김): 렌 {ch['configured_art_height_mm']:.0f}mm 그림({ch['effective_ppi'][0]}ppi)을 잘라내지 않고 통째로 보여줍니다. 소유자 요청(\"조금만 오른쪽은 문제 없지 않아?\"에 \"ㅇㅇ\")대로 뱀과 함께 2.0mm 더 오른쪽으로 밀어 홈 중심 x={seat['tab_cx_scene_mm'][0]:.1f}mm(V4의 170mm에서 도합 9.0mm 이동)했고, 소유자 요청(\"그리고 문을 모든 에셋의 앞으로 끌고 나와\")대로 문 두 판을 맨 앞 행 11로 옮기며 렌 홈도 행 12→{ch['depth_row_mm']:.0f}로 재배치해 문 판 뒷면-렌 앞면 사이 5T 1.0mm·3T 3.0mm 물리 여유(0.4mm hard check)를 확보했습니다(그림 크기는 V13의 78.5mm 그대로, 돌기 18mm·홈 18.8mm·리서 폭 12.25mm·테두리 1.0mm도 그대로). 문이 앞에 서므로 인쇄 오른쪽 가장자리(210.5mm)가 오른문 인쇄(208.5mm)를 2.0mm 지나 그 뒤로 들어가지만 이는 의도된 가림이고(겹침 7.62mm², 측정·기록), 물리 여유가 hard check입니다(서로 다른 깊이행이라 판끼리 닿지 않습니다). 그리고 소유자 요청(\"이거 좀 시야로 볼때 이상하니까 문을 위로 올리는거 보정치 주는거 어캐 생각해?\"에 \"ㅇㅇ\")대로 문 두 판을 그림 아래 4.0mm 무인쇄 투명 리서로 받침 위로 4.0mm 올려 칼선 윗변이 받침 위 96.0mm(조립 99.0mm, 뒷판보다 4.0mm 위)에 오게 했습니다 - 눈높이에서 문 윗변이 뒷판 윗변과 맞아 보이는 보정이며 돌기·홈·그림·축은 그대로입니다(빌더가 검증). "
        f"긴 쪽 부츠 바닥이 받침 윗면 {feet[1]['lowest_ink_above_base_top_mm']:.1f}mm(투명 테두리 1.0mm), 다른 부츠가 {feet[2]['lowest_ink_above_base_top_mm']:.1f}mm, 칼끝이 {feet[0]['lowest_ink_above_base_top_mm']:.1f}mm에 있어 다리가 받침까지 내려온 앉은 자세입니다(V6 그대로). "
        f"발밑 돌기 창에서 실루엣이 12mm 하중경로 하한보다 좁으므로 bud-guard가 다리 사이(홈 중심 x={seat['tab_cx_scene_mm'][0]:.0f}mm)에 폭 {riser['width']}mm 투명 리서를 홈 선 위 {riser['top_above_slot_line']}mm까지 세웠습니다(인쇄 없음, 엉덩이 아래 유일한 지지). "
        f"뱀 {sn['art_mm'][1]:.0f}mm(55mm의 0.936배, 돌기·홈·테두리는 그대로)는 렌과 같은 2.0mm를 더 오른쪽으로 밀어 x={sn['art_center_x_mm']:.1f}mm(행 {sn['depth_row_mm']} 그대로, V4의 115mm에서 도합 9.0mm; 꼬리 끝 145.3mm가 렌 인쇄 왼쪽 가장자리 148.3mm에서 3.0mm 왼쪽, 둘 사이 관계는 그대로)입니다. "
        f"문은 소유자의 수정(\"문하고 배경 높이만 좀 맞춰주고\", V15 \"이거 좀 시야로 볼때 이상하니까 문을 위로 올리는거 보정치 주는거 어캐 생각해?\"에 \"ㅇㅇ\")대로 06_lattice_doors.png의 격자 문 좌우를 각각 {dl['art_mm'][0]:.1f}×{dl['art_mm'][1]:.1f}mm / {dr['art_mm'][0]:.1f}×{dr['art_mm'][1]:.1f}mm 판(V8 85mm의 {dl['scale_vs_v8_85mm']}배, 투명 테두리 1.0mm, 18mm 돌기, 행 {dl['depth_row_mm']}, V8과 같은 축, V14에 맨 앞 행으로 홈 이동)으로 확대해 칼선 윗변이 받침 위 {dl['cut_top_above_base_top_mm']:.1f}mm, 즉 뒷판({hm['backdrop_cut_top_above_base_top_mm']:.1f}mm, 조립 {hm['backdrop_assembled_height_mm']:.1f}mm)보다 4.0mm 위에 오도록 했습니다(V15 눈높이 보정: 그림 아래 4.0mm 무인쇄 투명 리서로 판을 아래로 연장해 그림을 받침 위로 4.0mm 올리고 돌기·홈은 그대로, V9–V14는 뒷판과 꼭 같은 높이였습니다; 장면 x {dl['plate_cut_bounds_in_scene_mm']['x'][0]:.1f}–{dl['plate_cut_bounds_in_scene_mm']['x'][1]:.1f}mm, x {dr['plate_cut_bounds_in_scene_mm']['x'][0]:.1f}–{dr['plate_cut_bounds_in_scene_mm']['x'][1]:.1f}mm). 격자 구멍은 이 크기에서도 테두리 후 2.5mm 미만이라 자르지 않고 밤하늘색으로 인쇄했습니다. "
        f"매화 나무는 한 조각(V8 결정 \"벚꽃-나무는 하나여야지\") 그대로이고, V11 크기(93mm) 그대로에 소유자 요청(\"벛꽃 나무가 문 뒤로가게 조정\")대로 홈을 뒷행 52.5으로 옮겨 캐릭터들 뒤에 서게 했고, V16 소유자 요청(\"매화 왼쪽문에 거의 붙일듯 말듯 기둥을 붙일까?\"에 \"ㅇㅇ\")대로 줄기 밑동 축을 x 96.0→89.1로 6.9mm 왼쪽으로 당겨 정면에서 줄기가 왼문 바깥 테두리 칼선에서 1.06mm - 거의 붙을듯, 안 겹침 - 에 서게 했습니다(hard check: 바닥 1.0mm·위 1.5mm)(뒷판 홈은 행 56→58로, 나무 판이 뒷판에서 5T 0.5mm·3T 2.5mm 여유, V14부터 문은 맨 앞 행; 빌더가 검증): 03_blossom_tree.png 전체(줄기·가지·꽃송이)를 {tr['configured_art_height_mm']:.1f}mm 그림(V8 88mm의 {tr['scale_vs_v8_88mm']}배, V9 56mm의 {tr['scale_vs_v9_56mm']}배, 원본 {tr['embedded_ppi']}ppi)으로 원본 해상도에서 시계방향 {tr['rotate_deg_clockwise']}° 돌려 통째로 세우는 판, 칼선 x {cb['x'][0]:.1f}–{cb['x'][1]:.1f}mm·받침 위 {cb['z_above_base_top'][0]:.1f}–{cb['z_above_base_top'][1]:.1f}mm(칼선 윗변 받침 위 {hm['tree_cut_top_above_base_top_mm']:.2f}mm, 조립 {hm['tree_assembled_height_mm']:.2f}mm = 뒷판 윗선(칼선 92.0·조립 95.0mm)보다 9.1mm 아래(눈높이 보정이 된 문 윗선 96.0·조립 99.0mm보다는 13.1mm 아래), 그 선을 넘지 않음을 빌더가 검증), 줄기 밑동 x≈{tr['tab_x_scene_mm']:.1f}mm 18mm 돌기(홈 x는 V16에 96.0→89.1로 함께 이동, 행은 V12에 31→52.5 이동), 좁은 뿌리 아래 {triser['riser_width_mm']}mm 투명 리서(홈 선 위 {triser['riser_top_above_slot_mm']}mm). 이 크기의 나무(칼선 폭 {cb['x'][1]-cb['x'][0]:.1f}mm)는 문과 렌 사이 {ov['character']['x_overlap_mm'][0]-dl['plate_cut_bounds_in_scene_mm']['x'][1]:.0f}mm 폭에 들어가지 못하므로 나무는 홀로 있는 뒷행 52.5에 서고(같은 행 충돌 없음, 빌더가 검증) 정면에서는 오른쪽 부분이 뱀(앞행 23) 뒤({ov['snake']['cut_overlap_mm2']:.0f}mm² = 나무 판의 {clr['tree_cut_pct_behind_the_serpent']}%), 캐노피 오른쪽 끝이 렌 칼선 왼쪽 가장자리보다 {cb['x'][1]-ov['character']['x_overlap_mm'][0]:.1f}mm 뒤({ov['character']['cut_overlap_mm2']:.0f}mm² = {clr['tree_cut_pct_behind_len']}%), 왼쪽 위 꽃송이 {ov['door_left']['cut_overlap_mm2']:.0f}mm²가 왼쪽 문 오른쪽 위 모서리에 가려집니다(V12부터 나무가 캐릭터들 뒤, V14부터 문이 모든 판 앞, V16부터 줄기가 왼문에 거의 붙듯; 서로 다른 깊이 행이라 물리적으로 겹치지 않음; 모두 측정·기록). 줄기 밑동 x는 받침 선에서 뱀 인쇄 왼쪽 가장자리({clr['serpent_printed_ink_left_edge_near_the_base_line_mm']:.1f}mm)보다 왼쪽이고, 인쇄된 줄기 밑동은 뱀 인쇄에서 {clr['printed_trunk_base_to_serpent_ink_near_the_base_line_mm']:.1f}mm, 줄기 밑동 구역(z≤8mm)은 왼쪽 문 칼선에서 {clr['trunk_base_region_z8_to_left_door_cut_mm']:.1f}mm - 거의 붙을듯 안 겹침 - 에 서 있습니다(빌더 hard check). "
        f"절단 골격은 V8과 같은 88mm 기준 1.5mm 열기(같은 가지·꽃잎을 자름)를 그대로 쓰고, 테두리 1.0mm·닫기 1.25mm·연결재 {tr['connector_width_mm']}mm·구멍 2.5mm 규칙은 새 크기의 mm로 적용했습니다. 가지·꽃송이 사이는 실제 칼선 구멍({len(tr['openings_in_scene_mm'])}개, 하늘·달이 보임)이고, 골격에서 떨어진 꽃송이 {tr['detached_clusters']}개는 각자의 가지를 따라 {tr['connector_width_mm']}mm 폭 투명 연결재(가지 인쇄)로 붙였으며, 칼선으로 못 자르는 좁은 틈({tr['printed_sky_fill_mm2']:.0f}mm²)은 투명 아크릴 대신 밤하늘색으로 인쇄했습니다(인쇄 안쪽 여백은 이번에 0.6→0.65mm로 넓혀 0.5mm 잉크-칼선 검사의 여유를 확보했습니다). 최소 폭 {tr['minimum_feature_mm']}mm, 구멍 가장자리 최소 폭 {tr['minimum_feature_with_openings_mm']}mm. 캐노피는 시안처럼 오른쪽 위로 뻗어 달을 가로지르며, 나무 판의 {clr['tree_cut_pct_behind_the_serpent']}%가 뱀(행 23) 뒤에 가려집니다. "
        f"달(지름 {md['diameter_mm']:.0f}mm)은 나무 판 바디에 가려지는 비율 {md['pct_behind_the_tree_plate_body']}%, 앞 판 인쇄에 가려지지 않은 비율 {md['visible_pct_against_printed_ink_of_front_plates']}%입니다(V8 61%·38%, V9 3%·74%, V10 48%·45%, V11 42%·52%; 시안처럼 나무가 달을 대부분 가로지름).")
    dst=srev['depth_stack_mm'];vis=srev['visibility_front_view_pct'];wide=srev['wide_slot']
    sooplin_composition=(f"{srev['product'].split()[-1]} 구도(제공 시안 15_diorama_concept_art.png의 왼쪽 조립도를 그대로, 소유자 결정(\"벤치 에셋 deprecated\")으로 벤치를 빼고 소유자 요청(\"숲린이 발판이 좀 작네 불안하니까 좀더 키우자\")대로 수프린 발판을 2배로): 구름 칼선 받침 {srev['base_mm'][0]:.2f}×{srev['base_mm'][1]:.1f}mm(받침 그림 {srev['base_art_mm'][0]:.0f}×{srev['base_art_mm'][1]:.1f}mm) 위에 스탠디 {srev['standing_plates']}개가 홈 행 19/24.5/30/36/40/51/62 사다리로 서고, 홈은 {sooplin_slots}개(수프린 것만 {wide['source_slot_mm']}mm, 나머지 {sooplin_slots-1}개는 18.8mm)이며 최소 홈 간격 {srev['minimum_slot_gap_mm']['3T']:.2f}mm(3T)·{srev['minimum_slot_gap_mm']['5T']:.2f}mm(5T, 하트-리본)입니다. "
        f"분홍 고양이를 안은 수프린(88mm 그림)은 전면 중앙 장면 x 141(받침 그림이 그려둔 앞중앙 사각형 x 126.1-159.4와 거의 같은 축)에 {wide['tab_width_mm']:.0f}mm 돌기·{wide['source_slot_mm']}mm 홈·{wide['plinth_foot_mm']:.0f}mm 발판(V1a의 18/18.8/26에서 2배, 같은 중심·같은 행)으로 행 36에 앉습니다. 하트 이펙트(76mm 그림)는 그녀 상반신 앞 행 24.5에 서고 가운데 큰 하트는 투명 아크릴(잘라내지 않음)이라 수프린이 가운데로 보이며, 아랫점 돌기에 하중경로 {srev['load_path_floor_mm']:.0f}mm 하한을 채우는 8mm 플린트 리서가 붙습니다. "
        f"아치형 창 배경(95mm 그림)은 가장 뒷행 62에 돌기 2개(장면 x 174/226)로 넓은 판이 안정하게 서고, 금색 별(장면 x 191-216)은 수프린 머리 실루엣을 피해 {vis['window_star']:.1f}% 보입니다. 벚꽃 나무 좌·우(76/62mm 그림)는 같은 행 51에서 38mm 공기로 떨어져 있고, 가로등(72mm)은 왼나무 캐노피 앞 행 40, 화단(20mm)은 행 30, 리본(24mm, 활 모양 장식을 포함한 한 조각)은 앞중앙 행 19에 돌기 x 160(하트 돌기 x 137과 홈선을 공유하지 않음), 책(26mm)과 꽃 좌·우(16mm)가 같은 앞가장자리 행 19에 늘어섭니다. "
        f"최소 판 간격 {srev['minimum_piece_gap_mm']['3T']:.2f}mm(3T)·{srev['minimum_piece_gap_mm']['5T']:.2f}mm(5T), 같은 행 서있는 판 간격 {srev['same_row_standing_clearance_mm']}mm({srev['same_row_worst_pair'][0]}-{srev['same_row_worst_pair'][1]}), 앞에서 겹치는 판의 물리 공기 최악 {dst['worst_air_mm']['3T']}mm(3T)·{dst['worst_air_mm']['5T']}mm(5T, {dst['worst_pair']})로 {dst['floor_mm']}mm 하한을 지킵니다(빌더가 검증). 정면 가림률(기록용): 하트 {vis['heart']}%, 수프린 {vis['character']}%, 리본 {vis['ribbon']:.0f}% 보임. 받침 그림이 그려둔 5개 사각형은 인쇄된 라벨 장식으로 남고 실제 홈은 12개입니다.")
    common=f'''**현재 선택: 3T. A3 가로 420×297mm, 실제 크기 100%, 자동 맞춤 해제.**

| 구분 | 시트 | 구성 |
|---|---|---|
| 현재 1 | [혼합 A3 1: 추가 이미지 + 새튀 + 카데나 판 2개](02_extra_sheet/3T/sheet_01) | 41조각 |
| 현재 2 | [혼합 A3 2: Len 일반·DOT + 튀잉 + 카데나 나머지](05_len/3T/sheet_01) | 15조각 |
| 별도 선택안 1 | [새 Len PAD](06_len_pad/3T/sheet_01) | 받침 1 + 파츠 6 = 7조각, 별도 A3 1장 |
| 별도 선택안 2 | [Len ORIGIN](07_len_origin/3T/sheet_01) | 받침 1 + 파츠 {origin_parts-1} = {origin_parts}조각, 별도 A3 1장 |
| 별도 선택안 3 | [Sooplin 디오라마](08_sooplin/3T/sheet_01) | 받침 1 + 스탠디 {sooplin_parts-1} = {sooplin_parts}조각, 별도 A3 1장 |

현재 확정 목록은 **2장 / 56조각**입니다. PAD·ORIGIN·Sooplin까지 별도로 출력하면 **5장 / {total_with_optional}조각**입니다.
단팽이 1개·단풍바람 로고 키링 2개는 제외했습니다. 카데나는 독립 판 없이 두 시트에 나누었습니다.
Python으로 실제 외곽을 회전·이동해 충돌과 간격을 검사했습니다. 56조각의 구멍을 뺀 재료 면적이 A3 한 장보다 크고 두 장 배치가 성립하므로, 현재 구성의 최소 장수는 2장입니다. 수치는 `A3_VALIDATION.json`의 `minimum_sheet_proof`에 있습니다.
PAD는 다른 받침·배경을 쓰는 별도 세트이며, 일반·DOT와 공통 받침을 쓰는 것으로 합치지 않았습니다.
줄줄이 키링 8종은 추가 이미지와 Len에 4개씩 들어 있습니다. 독립 키링 대지는 없습니다.
시험편·샘플 받침·시험키는 어느 현재 파일과 ZIP에도 포함하지 않습니다.

## 제작 파일

- `01_PRINT.pdf` / `01_PRINT_300ppi.png`: 인쇄. PDF에 원래 그림 데이터를 보존했습니다.
- `03_CUT_ONLY.pdf` / `.svg`: 재단. 빨강 #FF0000, 선 두께 **0.001mm**, 안쪽 홈·구멍 먼저.
- `02_MASTER.pdf`: 원본 그림 데이터를 유지한 레이어 PDF.
- `02_MASTER.ai`: PDF 호환 레이어 AI. 편집용 그림은 600ppi, 칼선은 벡터입니다.
- `02_MASTER.vectorcraft`: 네이티브 편집본.
- `04_WHITE_INK_MASK`: 제공된 백색판만 유지. 별도 백색이 없는 그림은 RIP에서 설정합니다.
- `preview.png`, `cut_detail.png`, `PREVIEW_NOT_FOR_CUT.pdf`: 검토용. 재단 파일로 사용하지 않습니다.

파란 사각형은 대지 가장자리에서 4mm 들어간 위치 기준이며 자르지 않습니다.
인쇄·백색·재단 원점과 배율을 동일하게 사용합니다. 조각 간격 3mm 이상, 가장자리 8mm 이상입니다.
도트 렌은 요청에 따라 그림 높이76→50mm로 줄이고 발 아래 돌기를 새로 만들었습니다. 그 외 그림·홈·구멍·돌기는 원래 크기입니다. 외부 30조각의 보호 칼선도 그대로입니다.
ZIP에는 인쇄 PNG·백색 PNG·재단 PDF/SVG·시안·치수 기록이 있습니다. 편집본과 인쇄 PDF는 시트 폴더에서 받습니다.

## 두께와 조립

현재 선택은 **3T**입니다. 추가 이미지·Len·PAD의 5T 파일은 별도 대안이며 둘 다 출력하는 구성이 아닙니다.
카데나는 제공 원본의 약3.2mm 홈·3mm 돌기, 좌우 홈 약0.195mm 높이 차이를 유지했습니다. 5T용이 아닙니다.
Len 공통 받침275×60mm와8개 홈은 유지했습니다. 일반 렌76mm, 도트 렌50mm이며 같은 캐릭터 홈에 교체합니다. 도트 발 아래 돌기는18mm 폭·3T 삽입깊이2.6mm이며, 칼 때문에 왼쪽으로 치우쳤던 위치를 발 중심으로 옮겼습니다.
PAD 받침은280×71.2235mm이며 자체 8개 홈을 사용합니다. 기존 Len과 치수가 다릅니다.
ORIGIN 받침도280×71.2235mm이며 홈{origin_slots}개, 투명 테두리{rev['clear_border_mm']:.1f}mm(모든 판 동일)입니다. 뒤→앞: 하늘(창 자리까지 이어 붙임)·달구름을 인쇄한 뒷판 1장(행 58, 조립 높이 95.0mm; 나무를 뒷판 앞에 넣으려고 V12에 홈을 56→58로 옮김, 판은 그대로) → 한 조각 나무 판(줄기·가지·꽃송이, 행 52.5, 캐릭터들 뒤, 줄기가 왼문에 1.06mm 거의 붙듯 - V16 당김, 칼선 윗변이 뒷판보다 9.1mm 아래) → 뱀(행 23, 렌과 함께 V10 대비 도합 9.0mm 오른쪽, 51.5mm 그림) → 받침에 앉은 렌(그림 전체, 행 17, 78.5mm 그림) → 격자 문 판 좌·우(맨 앞 행 11, 모든 판 앞, 뒷판보다 4.0mm 높은 99.0mm - 그림 아래 4.0mm 무인쇄 투명 리서 눈높이 보정, 오른문이 렌 인쇄 오른쪽 가장자리 2.0mm를 가림).
Sooplin 받침은{srev['base_mm'][0]:.2f}×{srev['base_mm'][1]:.1f}mm(구름 칼선)이며 홈{sooplin_slots}개(수프린 홈만 {wide['source_slot_mm']}mm, 나머지 {sooplin_slots-1}개는 18.8mm), 투명 테두리{srev['clear_border_mm']:.1f}mm입니다. 뒤→앞: 아치형 창 배경(행 62) → 벚꽃 나무 좌·우(행 51) → 가로등(행 40) → 수프린(행 36, 2배 발판) → 화단(행 30) → 하트 이펙트(행 24.5, 가운데 투명) → 리본·책·꽃(맨 앞 행 19).
{origin_composition}
{sooplin_composition}
실물 재단·끼움·커프·인쇄 정합은 아직 검증하지 않았습니다.

[칼선 검사](../LASER_PATH_AUDIT.json) · [A3 검사](A3_VALIDATION.json) · [정리·원본 보존 검사](../REPOSITORY_AUDIT.json)

이전 제작판·시험편·중복 ZIP은 [raw 보관 브랜치](https://github.com/ark1st/dpbr_goods/tree/raw)에 있습니다. 새 제작에 사용하지 마세요.
'''
    write(BASE/'README.md','# A3 제작 파일 · 현재 3T\n\n'+common)
    titles={'02_extra_sheet':'혼합 A3 1 · 추가 이미지·새튀·카데나 판2개 · 41조각','05_len':'혼합 A3 2 · Len·튀잉·카데나 나머지3개 · 15조각','06_len_pad':'Len PAD · 별도 선택안 7조각','07_len_origin':f'Len ORIGIN · 별도 선택안 {origin_parts}조각','08_sooplin':f'Sooplin 디오라마 · 별도 선택안 {sooplin_parts}조각'}
    for cat,title in titles.items():
        text='[현재 3T 제작 파일](3T/sheet_01) · [선택 대안 5T](5T/sheet_01)\n\n![3T 배치](3T/sheet_01/preview.png)\n\n![5T 대안 배치](5T/sheet_01/preview.png)\n'
        if cat=='02_extra_sheet':
            text+='\n현재3T는41조각(카데나 뒤쪽 판2개 포함), 5T대안은39조각(카데나 제외)입니다. 단팽이·단풍바람 로고 키링은 모두 제외했습니다. 카데나의 나머지3개는 혼합A3 2에 있습니다. 조립 순서는 뒤에서 배경0→효과1→캐릭터2→효과3입니다.\n'
        if cat=='05_len':
            for product,name in [('len_diorama_v1','assembly.png')]:
                shutil.copy2(source_path(f'output/{product}/3T/preview/assembly.png'),BASE/cat/name)
            from len_dot_part import render_comparison
            render_comparison(ROOT,BASE/cat/'assembly_dot.png',cfg['len_dot_revision'])
            text+='\n공통 배경·받침 한 세트에 일반76mm·DOT50mm 캐릭터를 교체합니다. 발 아래 돌기 폭18mm, 삽입깊이3T2.6mm. 중복 받침·시험편 없음. 3T에 카데나 나머지3개를 함께 배치했습니다. 5T 대안에는 카데나가 없습니다.\n\n![일반 조립 참고](assembly.png)\n\n![일반·DOT 실제 크기 비율과 새 발 돌기](assembly_dot.png)\n'
        if cat=='06_len_pad':
            shutil.copy2(source_path('output/len_diorama_pad_v1/3T/preview/assembly.png'),BASE/cat/'assembly.png')
            text+='\n별도 세트입니다. 현재 확정2장에 자동 추가하지 않습니다. 받침280×71.2235mm, 파츠6개, 홈8개. 그림·홈·돌기는 원본 크기이며 시험편 없음.\n\n뒤→앞: 별밤·산맥 배경 → 매화 좌·우 → 용·캐릭터 → 분홍 구름.\n\n![조립 참고](assembly.png)\n'
        if cat=='07_len_origin':
            shutil.copy2(source_path(origin_preview),BASE/cat/'assembly.png')
            text+=f'\n별도 세트입니다. 현재 확정2장에 자동 추가하지 않습니다. 받침280×71.2235mm, 파츠{origin_parts-1}개, 홈{origin_slots}개, 투명 테두리{rev["clear_border_mm"]:.1f}mm(모든 판 동일). 그림·홈·돌기는 원본 크기이며 시험편 없음.\n\n뒤→앞: 하늘(창 자리까지 이어 붙임)·달구름을 인쇄한 뒷판 1장(행 58) → 한 조각 나무 판(줄기·가지·꽃송이, 행 52.5, 뱀·렌 뒤, 줄기가 왼문에 1.06mm 거의 붙듯 - V16 당김, 칼선 윗변이 뒷판보다 9.1mm 아래, 가지 사이 구멍으로 하늘·달이 보임) → 뱀 → 받침에 앉은 렌(그림 전체, 다리·부츠·칼 포함) → 격자 문 판 좌·우(맨 앞 행 11, 모든 판 앞, 뒷판보다 4.0mm 높음 - 그림 아래 4.0mm 투명 리서). 조립 시안은 투명 아크릴을 투명하게 그리며, 오른쪽 위에 정면 뷰(문이 뒷판보다 4.0mm 위 - 눈높이 보정, 맨 앞 문이 렌 오른쪽 가장자리를 가림, 뱀·렌 오른쪽 이동, 나무 줄기가 왼문에 1.06mm 거의 붙듯 - V16)를 함께 넣었습니다.\n\n{origin_composition}\n\n![조립 참고](assembly.png)\n'
        if cat=='08_sooplin':
            shutil.copy2(source_path(sooplin_preview),BASE/cat/'assembly.png')
            h3=srev['assembled_heights_mm']['3T']
            text+=f'\n별도 세트입니다. 현재 확정2장에 자동 추가하지 않습니다. 받침{srev["base_mm"][0]:.2f}×{srev["base_mm"][1]:.1f}mm(구름 칼선), 스탠디{sooplin_parts-1}개, 홈{sooplin_slots}개, 투명 테두리{srev["clear_border_mm"]:.1f}mm(모든 판 동일). 그림·홈·돌기는 원본 크기이며 시험편 없음.\n\n뒤→앞: 아치형 창 배경(야경·금색 별, 행 62, 돌기 2개 x 174/226, 조립 높이 {h3["window"]:.1f}mm) → 벚꽃 나무 좌·우(행 51, {h3["tree_left"]:.1f}/{h3["tree_right"]:.1f}mm, 같은 행에서 38mm 공기) → 가로등(행 40, {h3["lamp"]:.1f}mm) → 분홍 고양이를 안은 수프린(행 36, {h3["character"]:.1f}mm, 36mm 돌기·36.8mm 홈·44mm 발판 - V2 2배 발판) → 화단(행 30) → 하트 이펙트(행 24.5, {h3["heart"]:.1f}mm, 가운데 투명 아크릴 - 수프린이 가운데로 보임, 아랫점 돌기에 8mm 플린트 리서) → 리본·책·꽃 좌우(맨 앞 행 19, 리본 돌기 x 160은 하트 돌기 x 137과 홈선을 공유하지 않음).\n\n{sooplin_composition}\n\n![조립 참고](assembly.png)\n'
        write(BASE/cat/'README.md',f'# {title}\n\n'+text+'\n실물 검증 전입니다. [전체 출력 안내](../README.md)\n')
    included={'01_PRINT_300ppi.png','03_CUT_ONLY.pdf','03_CUT_ONLY.svg','04_WHITE_INK_MASK_300ppi.png','preview.png','cut_detail.png','README.md','validation.json'}
    for group,pages in m['groups'].items():
        archive=BASE/(group.replace('/','_')+'_A3.zip')
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
            for p in [BASE/'README.md',BASE/group.split('/')[0]/'README.md']:
                z.write(p,p.relative_to(OUT).as_posix())
            for page in pages:
                for name in sorted(included):
                    p=OUT/page['folder']/name;z.write(p,p.relative_to(OUT).as_posix())
        assert archive.stat().st_size<100*1024*1024
    write(OUT/'README.md',f'''# 현재 제작 파일

**선택 재료 3T · A3 420×297mm · 실제 크기100%. 시험편 없음.**

1. [혼합 A3 1 · 추가 이미지·새튀·카데나 판2개 · 41조각](a3_release/02_extra_sheet/3T/sheet_01)
2. [혼합 A3 2 · Len·튀잉·카데나 나머지3개 · 15조각](a3_release/05_len/3T/sheet_01)

현재 확정분 **A3 최소2장 / 56조각**. 단팽이·단바 로고 키링 제외. 도트 렌50mm·발 아래 돌기 수정. [전체 안내·두께별 대안·검사](a3_release)

별도 선택안: [새 Len PAD · 7조각 / A3 1장](a3_release/06_len_pad/3T/sheet_01), [Len ORIGIN · {origin_parts}조각 / A3 1장](a3_release/07_len_origin/3T/sheet_01)과 [Sooplin 디오라마 · {sooplin_parts}조각 / A3 1장](a3_release/08_sooplin/3T/sheet_01). 이 셋까지 출력하면 총5장·{total_with_optional}조각입니다.

[이전 파일·원본 백업(raw)](https://github.com/ark1st/dpbr_goods/tree/raw) · [main 소스](https://github.com/ark1st/dpbr_goods/tree/main)

[칼선 전수 검사](LASER_PATH_AUDIT.json) · [전체 제작 검사](RELEASE_VALIDATION.json) · [저장소·보존 검사](REPOSITORY_AUDIT.json) · [퇴역 기록](RETIRED.json)

실물 재단·끼움·인쇄 정합은 미검증입니다. 5T는 대안이며 현재3T와 함께 출력하지 않습니다.
''')
    print('Packaged registered A3 pages only; current index replaced',flush=True)

if __name__=='__main__':main()
