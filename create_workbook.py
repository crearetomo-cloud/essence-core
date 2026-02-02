import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime

# ワークブックを作成
wb = openpyxl.Workbook()

# デフォルトシートを削除
if 'Sheet' in wb.sheetnames:
    wb.remove(wb['Sheet'])

# スタイル定義
header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=12)
title_font = Font(bold=True, size=14)
subtitle_font = Font(bold=True, size=11)
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

def set_header_style(cell):
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', vertical='center')

def set_border(cell):
    cell.border = border

# ============================================
# シート1: 価値観の明確化
# ============================================
ws1 = wb.create_sheet("1. 価値観の明確化")

row = 1
ws1.merge_cells(f'A{row}:D{row}')
ws1[f'A{row}'] = "価値観100リスト診断"
ws1[f'A{row}'].font = title_font
ws1[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

row = 3
ws1[f'A{row}'] = "重要度"
ws1[f'B{row}'] = "価値観"
ws1[f'C{row}'] = "なぜ重要か"
ws1[f'D{row}'] = "今の行動"
set_header_style(ws1[f'A{row}'])
set_header_style(ws1[f'B{row}'])
set_header_style(ws1[f'C{row}'])
set_header_style(ws1[f'D{row}'])

# 価値観リスト
values = [
    "愛情", "友情", "家族", "信頼", "共感", "協調性", "チームワーク", "人間関係", "コミュニケーション", "親密さ",
    "成長", "学習", "自己実現", "自己啓発", "挑戦", "進歩", "向上心", "知識", "スキル向上", "専門性",
    "自由", "独立", "自律", "自主性", "柔軟性", "選択の自由", "時間の自由", "経済的自立", "精神的独立", "自己決定",
    "創造性", "表現", "芸術", "イノベーション", "独創性", "美", "デザイン", "音楽", "文学", "アート",
    "貢献", "社会貢献", "奉仕", "利他主義", "社会正義", "環境保護", "持続可能性", "ボランティア", "慈善活動", "社会変革",
    "成功", "達成", "目標達成", "成果", "勝利", "優秀さ", "卓越性", "リーダーシップ", "影響力", "権力",
    "安定", "安全", "安心", "セキュリティ", "確実性", "予測可能性", "リスク回避", "経済的安定", "健康", "長期的安定",
    "楽しさ", "喜び", "幸福", "満足感", "充実感", "エンターテイメント", "遊び心", "ユーモア", "冒険", "刺激",
    "誠実さ", "正直", "誠実性", "信頼性", "責任感", "誠実", "道徳", "倫理", "誠実な行動", "誠実な関係",
    "多様性", "受容", "寛容", "オープンマインド", "理解", "尊重", "包括性", "平等", "公平性", "多様な視点"
]

row = 4
for i, value in enumerate(values, 1):
    ws1[f'A{row}'] = ""
    ws1[f'B{row}'] = value
    ws1[f'C{row}'] = ""
    ws1[f'D{row}'] = ""
    set_border(ws1[f'A{row}'])
    set_border(ws1[f'B{row}'])
    set_border(ws1[f'C{row}'])
    set_border(ws1[f'D{row}'])
    row += 1

# 列幅調整
ws1.column_dimensions['A'].width = 10
ws1.column_dimensions['B'].width = 25
ws1.column_dimensions['C'].width = 40
ws1.column_dimensions['D'].width = 40

# 上位10個の価値観詳細
row += 2
ws1.merge_cells(f'A{row}:D{row}')
ws1[f'A{row}'] = "選んだ上位10個の価値観の深掘り"
ws1[f'A{row}'].font = title_font
ws1[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

row += 1
for i in range(1, 11):
    ws1.merge_cells(f'A{row}:D{row}')
    ws1[f'A{row}'] = f"価値観{i}:"
    ws1[f'A{row}'].font = subtitle_font
    row += 1
    ws1[f'B{row}'] = "なぜこれが重要なのか:"
    ws1[f'B{row}'].font = Font(bold=True)
    ws1.merge_cells(f'C{row}:D{row}')
    ws1[f'C{row}'] = ""
    row += 1
    ws1[f'B{row}'] = "満たされていないとどう感じるか:"
    ws1[f'B{row}'].font = Font(bold=True)
    ws1.merge_cells(f'C{row}:D{row}')
    ws1[f'C{row}'] = ""
    row += 1
    ws1[f'B{row}'] = "今何をしているか:"
    ws1[f'B{row}'].font = Font(bold=True)
    ws1.merge_cells(f'C{row}:D{row}')
    ws1[f'C{row}'] = ""
    row += 1
    ws1[f'B{row}'] = "今後何をしたいか:"
    ws1[f'B{row}'].font = Font(bold=True)
    ws1.merge_cells(f'C{row}:D{row}')
    ws1[f'C{row}'] = ""
    row += 2

# ============================================
# シート2: 才能・強みの分析
# ============================================
ws2 = wb.create_sheet("2. 才能・強みの分析")

row = 1
ws2.merge_cells(f'A{row}:C{row}')
ws2[f'A{row}'] = "才能4タイプ分類"
ws2[f'A{row}'].font = title_font
ws2[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

row = 3
ws2[f'A{row}'] = "タイプ"
ws2[f'B{row}'] = "特徴"
ws2[f'C{row}'] = "チェック"
set_header_style(ws2[f'A{row}'])
set_header_style(ws2[f'B{row}'])
set_header_style(ws2[f'C{row}'])

types = [
    ("タイプA：行動系", "実行力が高い、決断力がある、行動が早い、結果を重視する、リスクを取れる"),
    ("タイプB：人間関係系", "人とのつながりを大切にする、コミュニケーション能力が高い、共感力がある、チームワークを重視する、人の成長を支援する"),
    ("タイプC：価値観系", "自分の価値観が明確、信念が強い、理想を追求する、意味や目的を重視する、自分らしさを大切にする"),
    ("タイプD：思考系", "分析力が高い、論理的思考が得意、戦略を立てるのが好き、知識を深めるのが好き、システム思考ができる")
]

row = 4
for type_name, features in types:
    ws2[f'A{row}'] = type_name
    ws2[f'B{row}'] = features
    ws2[f'C{row}'] = ""
    set_border(ws2[f'A{row}'])
    set_border(ws2[f'B{row}'])
    set_border(ws2[f'C{row}'])
    row += 1

ws2.column_dimensions['A'].width = 20
ws2.column_dimensions['B'].width = 60
ws2.column_dimensions['C'].width = 15

# 才能・強みリスト
row += 2
ws2.merge_cells(f'A{row}:C{row}')
ws2[f'A{row}'] = "才能・強みのリストアップ"
ws2[f'A{row}'].font = title_font
ws2[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

row += 1
ws2[f'A{row}'] = "No"
ws2[f'B{row}'] = "才能・強み"
ws2[f'C{row}'] = "具体例・活かし方"
set_header_style(ws2[f'A{row}'])
set_header_style(ws2[f'B{row}'])
set_header_style(ws2[f'C{row}'])

row += 1
for i in range(1, 16):
    ws2[f'A{row}'] = i
    ws2[f'B{row}'] = ""
    ws2[f'C{row}'] = ""
    set_border(ws2[f'A{row}'])
    set_border(ws2[f'B{row}'])
    set_border(ws2[f'C{row}'])
    row += 1

# 短所・弱みの認識と活かし方
row += 2
ws2.merge_cells(f'A{row}:C{row}')
ws2[f'A{row}'] = "短所・弱みの認識と活かし方"
ws2[f'A{row}'].font = title_font
ws2[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

row += 1
for i in range(1, 4):
    ws2.merge_cells(f'A{row}:C{row}')
    ws2[f'A{row}'] = f"短所・弱み{i}:"
    ws2[f'A{row}'].font = subtitle_font
    row += 1
    ws2[f'B{row}'] = "この短所がどのような場面で現れるか:"
    ws2[f'B{row}'].font = Font(bold=True)
    ws2.merge_cells(f'C{row}:C{row}')
    ws2[f'C{row}'] = ""
    row += 1
    ws2[f'B{row}'] = "この短所を強みとして活かす方法:"
    ws2[f'B{row}'].font = Font(bold=True)
    ws2.merge_cells(f'C{row}:C{row}')
    ws2[f'C{row}'] = ""
    row += 1
    ws2[f'B{row}'] = "この短所を補う方法:"
    ws2[f'B{row}'].font = Font(bold=True)
    ws2.merge_cells(f'C{row}:C{row}')
    ws2[f'C{row}'] = ""
    row += 2

# ============================================
# シート3: 100の質問
# ============================================
ws3 = wb.create_sheet("3. 100の質問")

row = 1
ws3.merge_cells(f'A{row}:C{row}')
ws3[f'A{row}'] = "「本当にやりたいこと」が一撃で見つかる100の質問"
ws3[f'A{row}'].font = title_font
ws3[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

row = 3
ws3[f'A{row}'] = "No"
ws3[f'B{row}'] = "質問"
ws3[f'C{row}'] = "回答"
set_header_style(ws3[f'A{row}'])
set_header_style(ws3[f'B{row}'])
set_header_style(ws3[f'C{row}'])

questions = [
    # 過去を振り返る質問（1-25）
    ("1", "子どもの頃、何をするのが一番楽しかったですか？", "過去"),
    ("2", "学生時代、夢中になったことは何ですか？", "過去"),
    ("3", "これまでの人生で、最も充実していた時期はいつですか？その時何をしていましたか？", "過去"),
    ("4", "これまでに成し遂げたことで、最も誇らしいことは何ですか？", "過去"),
    ("5", "過去に「時間を忘れて没頭した」経験はありますか？それは何でしたか？", "過去"),
    ("6", "これまでに「これは私のためになる」と感じたことは何ですか？", "過去"),
    ("7", "過去に学んだことで、今も役立っていることは何ですか？", "過去"),
    ("8", "これまでの人生で、最も影響を受けた出来事は何ですか？", "過去"),
    ("9", "過去に「もっと早く知りたかった」と思ったことは何ですか？", "過去"),
    ("10", "これまでに「これは私らしい」と感じた瞬間はいつですか？", "過去"),
    ("11", "過去に「これを続けたい」と思ったことは何ですか？", "過去"),
    ("12", "これまでの人生で、最も成長を感じた時期はいつですか？", "過去"),
    ("13", "過去に「これは私の使命だ」と感じたことはありますか？それは何ですか？", "過去"),
    ("14", "これまでに「これを人に伝えたい」と思ったことは何ですか？", "過去"),
    ("15", "過去に「これは私の才能だ」と感じたことは何ですか？", "過去"),
    ("16", "これまでの人生で、最も感謝していることは何ですか？", "過去"),
    ("17", "過去に「これを仕事にしたい」と思ったことはありますか？それは何ですか？", "過去"),
    ("18", "これまでに「これは私の価値観に合っている」と感じたことは何ですか？", "過去"),
    ("19", "過去に「これを解決したい」と思った問題は何ですか？", "過去"),
    ("20", "これまでの人生で、最も学びが多かった経験は何ですか？", "過去"),
    ("21", "過去に「これは私の強みだ」と感じたことは何ですか？", "過去"),
    ("22", "これまでに「これを追求したい」と思ったテーマは何ですか？", "過去"),
    ("23", "過去に「これは私の情熱だ」と感じたことは何ですか？", "過去"),
    ("24", "これまでの人生で、最も影響を与えられた人は誰ですか？その人は何を教えてくれましたか？", "過去"),
    ("25", "過去に「これを実現したい」と思った夢は何ですか？", "過去"),
    # 現在を分析する質問（26-50）
    ("26", "今、あなたが最も時間を使っていることは何ですか？", "現在"),
    ("27", "今、あなたが最もエネルギーを使っていることは何ですか？", "現在"),
    ("28", "今、あなたが最もお金を使っていることは何ですか？", "現在"),
    ("29", "今、あなたが最も学びたいことは何ですか？", "現在"),
    ("30", "今、あなたが最も改善したいことは何ですか？", "現在"),
    ("31", "今、あなたが最も楽しんでいることは何ですか？", "現在"),
    ("32", "今、あなたが最も悩んでいることは何ですか？", "現在"),
    ("33", "今、あなたが最も感謝していることは何ですか？", "現在"),
    ("34", "今、あなたが最も大切にしていることは何ですか？", "現在"),
    ("35", "今、あなたが最も興味を持っていることは何ですか？", "現在"),
    ("36", "今、あなたが最も得意なことは何ですか？", "現在"),
    ("37", "今、あなたが最も苦手なことは何ですか？", "現在"),
    ("38", "今、あなたが最もやりたくないことは何ですか？", "現在"),
    ("39", "今、あなたが最もやりたいことは何ですか？", "現在"),
    ("40", "今、あなたが最も必要としていることは何ですか？", "現在"),
    ("41", "今、あなたが最も不足していると感じることは何ですか？", "現在"),
    ("42", "今、あなたが最も満足していることは何ですか？", "現在"),
    ("43", "今、あなたが最も不満に感じていることは何ですか？", "現在"),
    ("44", "今、あなたが最も恐れていることは何ですか？", "現在"),
    ("45", "今、あなたが最も期待していることは何ですか？", "現在"),
    ("46", "今、あなたが最も影響を受けていることは何ですか？", "現在"),
    ("47", "今、あなたが最も大切にしている人間関係は何ですか？", "現在"),
    ("48", "今、あなたが最も学んでいることは何ですか？", "現在"),
    ("49", "今、あなたが最も成長していると感じることは何ですか？", "現在"),
    ("50", "今、あなたが最も情熱を注いでいることは何ですか？", "現在"),
    # 未来を描く質問（51-75）
    ("51", "5年後、あなたは何をしていると思いますか？", "未来"),
    ("52", "10年後、あなたはどんな人になっていたいですか？", "未来"),
    ("53", "もし時間とお金の制約がなかったら、何をしますか？", "未来"),
    ("54", "もし失敗を恐れなかったら、何に挑戦しますか？", "未来"),
    ("55", "もし誰にも評価されなくても、やりたいことは何ですか？", "未来"),
    ("56", "もし誰にも反対されなくても、やりたいことは何ですか？", "未来"),
    ("57", "もし今の自分が100歳になったら、何を後悔すると思いますか？", "未来"),
    ("58", "もし今の自分が100歳になったら、何を誇りに思うと思いますか？", "未来"),
    ("59", "もしあなたが世界を変えられるとしたら、何を変えますか？", "未来"),
    ("60", "もしあなたが誰かの役に立てるとしたら、誰の何の役に立ちたいですか？", "未来"),
    ("61", "もしあなたが何でも教えられるとしたら、何を教えたいですか？", "未来"),
    ("62", "もしあなたが何でも解決できるとしたら、何を解決したいですか？", "未来"),
    ("63", "もしあなたが何でも創造できるとしたら、何を創造したいですか？", "未来"),
    ("64", "もしあなたが何でも体験できるとしたら、何を体験したいですか？", "未来"),
    ("65", "もしあなたが何でも学べるとしたら、何を学びたいですか？", "未来"),
    ("66", "もしあなたが何でも挑戦できるとしたら、何に挑戦したいですか？", "未来"),
    ("67", "もしあなたが何でも実現できるとしたら、何を実現したいですか？", "未来"),
    ("68", "もしあなたが何でも貢献できるとしたら、何に貢献したいですか？", "未来"),
    ("69", "もしあなたが何でも影響を与えられるとしたら、何に影響を与えたいですか？", "未来"),
    ("70", "もしあなたが何でも残せるとしたら、何を残したいですか？", "未来"),
    ("71", "もしあなたが何でも伝えられるとしたら、何を伝えたいですか？", "未来"),
    ("72", "もしあなたが何でも追求できるとしたら、何を追求したいですか？", "未来"),
    ("73", "もしあなたが何でも深められるとしたら、何を深めたいですか？", "未来"),
    ("74", "もしあなたが何でも探求できるとしたら、何を探求したいですか？", "未来"),
    ("75", "もしあなたが何でも実践できるとしたら、何を実践したいですか？", "未来"),
    # 本質を探る質問（76-100）
    ("76", "あなたが「これが私の人生だ」と感じる瞬間はどんな時ですか？", "本質"),
    ("77", "あなたが「これが私の使命だ」と感じることは何ですか？", "本質"),
    ("78", "あなたが「これが私の価値だ」と感じることは何ですか？", "本質"),
    ("79", "あなたが「これが私の強みだ」と感じることは何ですか？", "本質"),
    ("80", "あなたが「これが私の才能だ」と感じることは何ですか？", "本質"),
    ("81", "あなたが「これが私の情熱だ」と感じることは何ですか？", "本質"),
    ("82", "あなたが「これが私の興味だ」と感じることは何ですか？", "本質"),
    ("83", "あなたが「これが私の夢だ」と感じることは何ですか？", "本質"),
    ("84", "あなたが「これが私の目標だ」と感じることは何ですか？", "本質"),
    ("85", "あなたが「これが私の願いだ」と感じることは何ですか？", "本質"),
    ("86", "あなたが「これが私の理想だ」と感じることは何ですか？", "本質"),
    ("87", "あなたが「これが私のビジョンだ」と感じることは何ですか？", "本質"),
    ("88", "あなたが「これが私の目的だ」と感じることは何ですか？", "本質"),
    ("89", "あなたが「これが私の意味だ」と感じることは何ですか？", "本質"),
    ("90", "あなたが「これが私の理由だ」と感じることは何ですか？", "本質"),
    ("91", "あなたが「これが私の本質だ」と感じることは何ですか？", "本質"),
    ("92", "あなたが「これが私の真実だ」と感じることは何ですか？", "本質"),
    ("93", "あなたが「これが私の核心だ」と感じることは何ですか？", "本質"),
    ("94", "あなたが「これが私のアイデンティティだ」と感じることは何ですか？", "本質"),
    ("95", "あなたが「これが私の存在意義だ」と感じることは何ですか？", "本質"),
    ("96", "あなたが「これが私の人生のテーマだ」と感じることは何ですか？", "本質"),
    ("97", "あなたが「これが私の人生の意味だ」と感じることは何ですか？", "本質"),
    ("98", "あなたが「これが私の人生の目的だ」と感じることは何ですか？", "本質"),
    ("99", "あなたが「これが私の人生の使命だ」と感じることは何ですか？", "本質"),
    ("100", "あなたが「これが私の人生の価値だ」と感じることは何ですか？", "本質"),
]

row = 4
current_category = ""
for no, question, category in questions:
    if category != current_category:
        current_category = category
        row += 1
        ws3.merge_cells(f'A{row}:C{row}')
        category_names = {"過去": "【過去を振り返る質問】", "現在": "【現在を分析する質問】", 
                         "未来": "【未来を描く質問】", "本質": "【本質を探る質問】"}
        ws3[f'A{row}'] = category_names[category]
        ws3[f'A{row}'].font = subtitle_font
        ws3[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
        row += 1
    
    ws3[f'A{row}'] = no
    ws3[f'B{row}'] = question
    ws3[f'C{row}'] = ""
    set_border(ws3[f'A{row}'])
    set_border(ws3[f'B{row}'])
    set_border(ws3[f'C{row}'])
    ws3[f'C{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

ws3.column_dimensions['A'].width = 5
ws3.column_dimensions['B'].width = 60
ws3.column_dimensions['C'].width = 50

# ============================================
# シート4: やりたいことの明確化
# ============================================
ws4 = wb.create_sheet("4. やりたいことの明確化")

row = 1
ws4.merge_cells(f'A{row}:B{row}')
ws4[f'A{row}'] = "「本当にやりたいこと」の統合と明確化"
ws4[f'A{row}'].font = title_font
ws4[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

row = 3
ws4[f'A{row}'] = "項目"
ws4[f'B{row}'] = "内容"
set_header_style(ws4[f'A{row}'])
set_header_style(ws4[f'B{row}'])

items = [
    ("最も頻繁に現れたテーマ・キーワード（10個）", ""),
    ("最も強く感じた感情・感覚（5個）", ""),
    ("最も明確になった方向性（3つ）", ""),
    ("私の「本当にやりたいこと」は", ""),
    ("なぜこれが「本当にやりたいこと」なのか", ""),
    ("この「本当にやりたいこと」が実現したら、どんな気持ちになりますか？", ""),
    ("この「本当にやりたいこと」を実現するために、必要なものは何ですか？", ""),
    ("この「本当にやりたいこと」を実現するために、今できることは何ですか？", ""),
    ("この「本当にやりたいこと」を実現するために、誰の協力が必要ですか？", ""),
    ("この「本当にやりたいこと」を実現するために、何を学ぶ必要がありますか？", ""),
    ("この「本当にやりたいこと」を実現するために、何を変える必要がありますか？", ""),
    ("この「本当にやりたいこと」を実現するために、何を手放す必要がありますか？", ""),
    ("この「本当にやりたいこと」を実現するために、何を手に入れる必要がありますか？", ""),
]

row = 4
for item, default in items:
    ws4[f'A{row}'] = item
    ws4[f'B{row}'] = default
    ws4[f'A{row}'].font = Font(bold=True)
    set_border(ws4[f'A{row}'])
    set_border(ws4[f'B{row}'])
    ws4[f'B{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

ws4.column_dimensions['A'].width = 50
ws4.column_dimensions['B'].width = 60

# ============================================
# シート5: ロードマップ
# ============================================
ws5 = wb.create_sheet("5. ロードマップ")

row = 1
ws5.merge_cells(f'A{row}:C{row}')
ws5[f'A{row}'] = "実現のためのロードマップ"
ws5[f'A{row}'].font = title_font
ws5[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

# ビジョン
row = 3
ws5.merge_cells(f'A{row}:C{row}')
ws5[f'A{row}'] = "ビジョンの明確化"
ws5[f'A{row}'].font = subtitle_font
ws5[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws5[f'A{row}'] = "期間"
ws5[f'B{row}'] = "項目"
ws5[f'C{row}'] = "内容"
set_header_style(ws5[f'A{row}'])
set_header_style(ws5[f'B{row}'])
set_header_style(ws5[f'C{row}'])

vision_items = [
    ("3年後", "どんな人になっているか", ""),
    ("3年後", "何をしているか", ""),
    ("3年後", "どんな生活をしているか", ""),
    ("5年後", "どんな人になっているか", ""),
    ("5年後", "何をしているか", ""),
    ("5年後", "どんな生活をしているか", ""),
    ("10年後", "どんな人になっているか", ""),
    ("10年後", "何をしているか", ""),
    ("10年後", "どんな生活をしているか", ""),
]

row += 1
for period, item, default in vision_items:
    ws5[f'A{row}'] = period
    ws5[f'B{row}'] = item
    ws5[f'C{row}'] = default
    set_border(ws5[f'A{row}'])
    set_border(ws5[f'B{row}'])
    set_border(ws5[f'C{row}'])
    ws5[f'C{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

# 目標設定
row += 1
ws5.merge_cells(f'A{row}:C{row}')
ws5[f'A{row}'] = "目標の設定"
ws5[f'A{row}'].font = subtitle_font
ws5[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws5[f'A{row}'] = "期間"
ws5[f'B{row}'] = "目標"
ws5[f'C{row}'] = "必要なもの・理由"
set_header_style(ws5[f'A{row}'])
set_header_style(ws5[f'B{row}'])
set_header_style(ws5[f'C{row}'])

goal_items = [
    ("10年後", "", ""),
    ("5年後", "", ""),
    ("1年後", "", ""),
    ("3ヶ月後", "", ""),
]

row += 1
for period, goal, needs in goal_items:
    ws5[f'A{row}'] = period
    ws5[f'B{row}'] = goal
    ws5[f'C{row}'] = needs
    set_border(ws5[f'A{row}'])
    set_border(ws5[f'B{row}'])
    set_border(ws5[f'C{row}'])
    ws5[f'C{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

# 行動計画
row += 1
ws5.merge_cells(f'A{row}:C{row}')
ws5[f'A{row}'] = "行動計画"
ws5[f'A{row}'].font = subtitle_font
ws5[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws5[f'A{row}'] = "期間"
ws5[f'B{row}'] = "項目"
ws5[f'C{row}'] = "行動内容"
set_header_style(ws5[f'A{row}'])
set_header_style(ws5[f'B{row}'])
set_header_style(ws5[f'C{row}'])

action_items = [
    ("今週", "月曜日", ""),
    ("今週", "火曜日", ""),
    ("今週", "水曜日", ""),
    ("今週", "木曜日", ""),
    ("今週", "金曜日", ""),
    ("今週", "土曜日", ""),
    ("今週", "日曜日", ""),
    ("今月", "第1週", ""),
    ("今月", "第2週", ""),
    ("今月", "第3週", ""),
    ("今月", "第4週", ""),
    ("今年", "1月", ""),
    ("今年", "2月", ""),
    ("今年", "3月", ""),
    ("今年", "4月", ""),
    ("今年", "5月", ""),
    ("今年", "6月", ""),
    ("今年", "7月", ""),
    ("今年", "8月", ""),
    ("今年", "9月", ""),
    ("今年", "10月", ""),
    ("今年", "11月", ""),
    ("今年", "12月", ""),
]

row += 1
for period, item, action in action_items:
    ws5[f'A{row}'] = period
    ws5[f'B{row}'] = item
    ws5[f'C{row}'] = action
    set_border(ws5[f'A{row}'])
    set_border(ws5[f'B{row}'])
    set_border(ws5[f'C{row}'])
    ws5[f'C{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

# リソースの整理
row += 1
ws5.merge_cells(f'A{row}:C{row}')
ws5[f'A{row}'] = "リソースの整理"
ws5[f'A{row}'].font = subtitle_font
ws5[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws5[f'A{row}'] = "カテゴリー"
ws5[f'B{row}'] = "項目"
ws5[f'C{row}'] = "内容"
set_header_style(ws5[f'A{row}'])
set_header_style(ws5[f'B{row}'])
set_header_style(ws5[f'C{row}'])

resource_items = [
    ("必要なスキル・知識", "1", ""),
    ("必要なスキル・知識", "2", ""),
    ("必要なスキル・知識", "3", ""),
    ("必要なスキル・知識", "4", ""),
    ("必要なスキル・知識", "5", ""),
    ("必要な人脈・ネットワーク", "1", ""),
    ("必要な人脈・ネットワーク", "2", ""),
    ("必要な人脈・ネットワーク", "3", ""),
    ("必要な人脈・ネットワーク", "4", ""),
    ("必要な人脈・ネットワーク", "5", ""),
    ("必要な資金・リソース", "1", ""),
    ("必要な資金・リソース", "2", ""),
    ("必要な資金・リソース", "3", ""),
    ("必要な資金・リソース", "4", ""),
    ("必要な資金・リソース", "5", ""),
    ("必要な環境・ツール", "1", ""),
    ("必要な環境・ツール", "2", ""),
    ("必要な環境・ツール", "3", ""),
    ("必要な環境・ツール", "4", ""),
    ("必要な環境・ツール", "5", ""),
]

row += 1
for category, item, content in resource_items:
    ws5[f'A{row}'] = category
    ws5[f'B{row}'] = item
    ws5[f'C{row}'] = content
    set_border(ws5[f'A{row}'])
    set_border(ws5[f'B{row}'])
    set_border(ws5[f'C{row}'])
    ws5[f'C{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

# 障害と対策
row += 1
ws5.merge_cells(f'A{row}:C{row}')
ws5[f'A{row}'] = "障害と対策"
ws5[f'A{row}'].font = subtitle_font
ws5[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
for i in range(1, 4):
    ws5.merge_cells(f'A{row}:C{row}')
    ws5[f'A{row}'] = f"予想される障害{i}:"
    ws5[f'A{row}'].font = subtitle_font
    row += 1
    ws5[f'B{row}'] = "この障害が起きる可能性:"
    ws5[f'B{row}'].font = Font(bold=True)
    ws5.merge_cells(f'C{row}:C{row}')
    ws5[f'C{row}'] = ""
    row += 1
    ws5[f'B{row}'] = "この障害を回避する方法:"
    ws5[f'B{row}'].font = Font(bold=True)
    ws5.merge_cells(f'C{row}:C{row}')
    ws5[f'C{row}'] = ""
    row += 1
    ws5[f'B{row}'] = "この障害が起きた時の対処法:"
    ws5[f'B{row}'].font = Font(bold=True)
    ws5.merge_cells(f'C{row}:C{row}')
    ws5[f'C{row}'] = ""
    row += 2

ws5.column_dimensions['A'].width = 15
ws5.column_dimensions['B'].width = 20
ws5.column_dimensions['C'].width = 50

# ============================================
# シート6: 振り返り
# ============================================
ws6 = wb.create_sheet("6. 振り返り")

row = 1
ws6.merge_cells(f'A{row}:B{row}')
ws6[f'A{row}'] = "進捗の確認と振り返り"
ws6[f'A{row}'].font = title_font
ws6[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

# 週次振り返り
row = 3
ws6.merge_cells(f'A{row}:B{row}')
ws6[f'A{row}'] = "週次振り返り（毎週日曜日）"
ws6[f'A{row}'].font = subtitle_font
ws6[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws6[f'A{row}'] = "項目"
ws6[f'B{row}'] = "内容"
set_header_style(ws6[f'A{row}'])
set_header_style(ws6[f'B{row}'])

weekly_items = [
    ("日付", ""),
    ("今週達成したこと", ""),
    ("今週学んだこと", ""),
    ("今週感じたこと", ""),
    ("来週の目標", ""),
    ("来週の行動計画", ""),
]

row += 1
for item, default in weekly_items:
    ws6[f'A{row}'] = item
    ws6[f'B{row}'] = default
    ws6[f'A{row}'].font = Font(bold=True)
    set_border(ws6[f'A{row}'])
    set_border(ws6[f'B{row}'])
    ws6[f'B{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

# 月次振り返り
row += 2
ws6.merge_cells(f'A{row}:B{row}')
ws6[f'A{row}'] = "月次振り返り（毎月末）"
ws6[f'A{row}'].font = subtitle_font
ws6[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws6[f'A{row}'] = "項目"
ws6[f'B{row}'] = "内容"
set_header_style(ws6[f'A{row}'])
set_header_style(ws6[f'B{row}'])

monthly_items = [
    ("日付", ""),
    ("今月達成したこと", ""),
    ("今月学んだこと", ""),
    ("今月感じたこと", ""),
    ("来月の目標", ""),
    ("来月の行動計画", ""),
]

row += 1
for item, default in monthly_items:
    ws6[f'A{row}'] = item
    ws6[f'B{row}'] = default
    ws6[f'A{row}'].font = Font(bold=True)
    set_border(ws6[f'A{row}'])
    set_border(ws6[f'B{row}'])
    ws6[f'B{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

# 年次振り返り
row += 2
ws6.merge_cells(f'A{row}:B{row}')
ws6[f'A{row}'] = "年次振り返り（毎年末）"
ws6[f'A{row}'].font = subtitle_font
ws6[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws6[f'A{row}'] = "項目"
ws6[f'B{row}'] = "内容"
set_header_style(ws6[f'A{row}'])
set_header_style(ws6[f'B{row}'])

yearly_items = [
    ("日付", ""),
    ("今年達成したこと", ""),
    ("今年学んだこと", ""),
    ("今年感じたこと", ""),
    ("来年の目標", ""),
    ("来年の行動計画", ""),
]

row += 1
for item, default in yearly_items:
    ws6[f'A{row}'] = item
    ws6[f'B{row}'] = default
    ws6[f'A{row}'].font = Font(bold=True)
    set_border(ws6[f'A{row}'])
    set_border(ws6[f'B{row}'])
    ws6[f'B{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

ws6.column_dimensions['A'].width = 25
ws6.column_dimensions['B'].width = 60

# 変化の記録
row += 2
ws6.merge_cells(f'A{row}:B{row}')
ws6[f'A{row}'] = "変化の記録"
ws6[f'A{row}'].font = title_font
ws6[f'A{row}'].alignment = Alignment(horizontal='center', vertical='center')

# 価値観の変化
row += 2
ws6.merge_cells(f'A{row}:B{row}')
ws6[f'A{row}'] = "価値観の変化"
ws6[f'A{row}'].font = subtitle_font
ws6[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws6[f'A{row}'] = "項目"
ws6[f'B{row}'] = "内容"
set_header_style(ws6[f'A{row}'])
set_header_style(ws6[f'B{row}'])

value_change_items = [
    ("日付", ""),
    ("以前の価値観", ""),
    ("現在の価値観", ""),
    ("変化の理由", ""),
]

row += 1
for item, default in value_change_items:
    ws6[f'A{row}'] = item
    ws6[f'B{row}'] = default
    ws6[f'A{row}'].font = Font(bold=True)
    set_border(ws6[f'A{row}'])
    set_border(ws6[f'B{row}'])
    ws6[f'B{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

# 目標の変化
row += 2
ws6.merge_cells(f'A{row}:B{row}')
ws6[f'A{row}'] = "目標の変化"
ws6[f'A{row}'].font = subtitle_font
ws6[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws6[f'A{row}'] = "項目"
ws6[f'B{row}'] = "内容"
set_header_style(ws6[f'A{row}'])
set_header_style(ws6[f'B{row}'])

goal_change_items = [
    ("日付", ""),
    ("以前の目標", ""),
    ("現在の目標", ""),
    ("変化の理由", ""),
]

row += 1
for item, default in goal_change_items:
    ws6[f'A{row}'] = item
    ws6[f'B{row}'] = default
    ws6[f'A{row}'].font = Font(bold=True)
    set_border(ws6[f'A{row}'])
    set_border(ws6[f'B{row}'])
    ws6[f'B{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

# 自己理解の深化
row += 2
ws6.merge_cells(f'A{row}:B{row}')
ws6[f'A{row}'] = "自己理解の深化"
ws6[f'A{row}'].font = subtitle_font
ws6[f'A{row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

row += 1
ws6[f'A{row}'] = "項目"
ws6[f'B{row}'] = "内容"
set_header_style(ws6[f'A{row}'])
set_header_style(ws6[f'B{row}'])

understanding_items = [
    ("日付", ""),
    ("新しく気づいたこと", ""),
    ("深まった理解", ""),
    ("次のステップ", ""),
]

row += 1
for item, default in understanding_items:
    ws6[f'A{row}'] = item
    ws6[f'B{row}'] = default
    ws6[f'A{row}'].font = Font(bold=True)
    set_border(ws6[f'A{row}'])
    set_border(ws6[f'B{row}'])
    ws6[f'B{row}'].alignment = Alignment(wrap_text=True, vertical='top')
    row += 1

# ファイルを保存
wb.save("オリジナル自己理解ワークブック.xlsx")
print("Excelファイルを作成しました: オリジナル自己理解ワークブック.xlsx")

