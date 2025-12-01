#!/usr/bin/env python3
"""
ErgoMaster Pro - Gerador de Relatórios Ergonômicos Profissionais
Sistema avançado para geração de laudos técnicos de avaliação ergonômica
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfgen import canvas
from datetime import datetime
import json
import sys

class ErgoReportGenerator:
    """Gerador profissional de relatórios ergonômicos"""
    
    def __init__(self, output_filename="relatorio_ergonomico.pdf"):
        self.filename = output_filename
        self.width, self.height = A4
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
        
    def _setup_custom_styles(self):
        """Configura estilos personalizados para o relatório"""
        
        # Título principal
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#0A2647'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        # Subtítulo
        self.styles.add(ParagraphStyle(
            name='CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#FF6B35'),
            spaceAfter=20,
            spaceBefore=20,
            fontName='Helvetica-Bold'
        ))
        
        # Seção
        self.styles.add(ParagraphStyle(
            name='Section',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#144272'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))
        
        # Texto normal justificado
        self.styles.add(ParagraphStyle(
            name='Justified',
            parent=self.styles['Normal'],
            fontSize=11,
            alignment=TA_JUSTIFY,
            spaceAfter=10
        ))
        
        # Destaque
        self.styles.add(ParagraphStyle(
            name='Highlight',
            parent=self.styles['Normal'],
            fontSize=12,
            textColor=colors.HexColor('#FF6B35'),
            fontName='Helvetica-Bold',
            spaceAfter=10
        ))
        
        # Rodapé
        self.styles.add(ParagraphStyle(
            name='Footer',
            parent=self.styles['Normal'],
            fontSize=9,
            textColor=colors.grey,
            alignment=TA_CENTER
        ))
    
    def _create_header_footer(self, canvas, doc):
        """Cria cabeçalho e rodapé em todas as páginas"""
        canvas.saveState()
        
        # Cabeçalho
        canvas.setStrokeColor(colors.HexColor('#FF6B35'))
        canvas.setLineWidth(2)
        canvas.line(2*cm, self.height - 2*cm, self.width - 2*cm, self.height - 2*cm)
        
        canvas.setFont('Helvetica-Bold', 16)
        canvas.setFillColor(colors.HexColor('#0A2647'))
        canvas.drawString(2*cm, self.height - 1.5*cm, "ERGOMASTER PRO")
        
        canvas.setFont('Helvetica', 10)
        canvas.setFillColor(colors.HexColor('#144272'))
        canvas.drawString(2*cm, self.height - 1.8*cm, "Relatório de Avaliação Ergonômica")
        
        # Data no canto direito
        canvas.setFont('Helvetica', 9)
        data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")
        canvas.drawRightString(self.width - 2*cm, self.height - 1.5*cm, f"Data: {data_atual}")
        
        # Rodapé
        canvas.setStrokeColor(colors.HexColor('#FF6B35'))
        canvas.setLineWidth(1)
        canvas.line(2*cm, 2*cm, self.width - 2*cm, 2*cm)
        
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(colors.grey)
        canvas.drawString(2*cm, 1.5*cm, "ErgoMaster Pro - Sistema Profissional de Avaliação Ergonômica")
        canvas.drawRightString(self.width - 2*cm, 1.5*cm, f"Página {doc.page}")
        
        canvas.restoreState()
    
    def generate_report(self, data):
        """Gera o relatório completo em PDF"""
        
        doc = SimpleDocTemplate(
            self.filename,
            pagesize=A4,
            rightMargin=2*cm,
            leftMargin=2*cm,
            topMargin=3*cm,
            bottomMargin=3*cm
        )
        
        story = []
        
        # ========== CAPA ==========
        story.append(Spacer(1, 3*cm))
        
        title = Paragraph("RELATÓRIO DE AVALIAÇÃO ERGONÔMICA", self.styles['CustomTitle'])
        story.append(title)
        story.append(Spacer(1, 0.5*cm))
        
        subtitle = Paragraph(f"Método: {data['method'].upper()}", self.styles['CustomSubtitle'])
        story.append(subtitle)
        story.append(Spacer(1, 2*cm))
        
        # Box de informações da empresa
        company_data = [
            ['DADOS DA EMPRESA', ''],
            ['Empresa:', data.get('empresa', 'Não informado')],
            ['CNPJ:', data.get('cnpj', 'Não informado')],
            ['Endereço:', data.get('endereco', 'Não informado')],
            ['Setor:', data.get('setor', 'Não informado')],
            ['Função:', data.get('funcao', 'Não informado')],
        ]
        
        company_table = Table(company_data, colWidths=[5*cm, 12*cm])
        company_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0A2647')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#144272')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 10),
            ('RIGHTPADDING', (0, 0), (-1, -1), 10),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ]))
        
        story.append(company_table)
        story.append(Spacer(1, 1*cm))
        
        # Dados do trabalhador
        worker_data = [
            ['DADOS DO TRABALHADOR AVALIADO', ''],
            ['Nome:', data.get('trabalhador', 'Não informado')],
            ['Matrícula:', data.get('matricula', 'Não informado')],
            ['Data de Admissão:', data.get('data_admissao', 'Não informado')],
        ]
        
        worker_table = Table(worker_data, colWidths=[5*cm, 12*cm])
        worker_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0A2647')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#144272')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 10),
            ('RIGHTPADDING', (0, 0), (-1, -1), 10),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ]))
        
        story.append(worker_table)
        story.append(PageBreak())
        
        # ========== METODOLOGIA ==========
        story.append(Paragraph("1. METODOLOGIA", self.styles['Section']))
        story.append(Spacer(1, 0.3*cm))
        
        methodology_text = self._get_methodology_text(data['method'])
        story.append(Paragraph(methodology_text, self.styles['Justified']))
        story.append(Spacer(1, 0.5*cm))
        
        # ========== RESULTADOS ==========
        story.append(Paragraph("2. RESULTADOS DA AVALIAÇÃO", self.styles['Section']))
        story.append(Spacer(1, 0.3*cm))
        
        # Tabela de resultado
        score = data.get('score', 0)
        level = data.get('level', 'N/A')
        
        result_data = [
            ['PONTUAÇÃO FINAL', 'NÍVEL DE RISCO'],
            [str(score), level],
        ]
        
        # Cor baseada no nível de risco
        risk_colors = {
            'RISCO NEGLIGÍVEL': colors.HexColor('#52B788'),
            'RISCO BAIXO': colors.HexColor('#52B788'),
            'RISCO LEVE': colors.HexColor('#52B788'),
            'RISCO MÉDIO': colors.HexColor('#FFB703'),
            'RISCO MODERADO': colors.HexColor('#FFB703'),
            'RISCO ALTO': colors.HexColor('#FF6B35'),
            'RISCO SIGNIFICATIVO': colors.HexColor('#FF6B35'),
            'RISCO MUITO ALTO': colors.HexColor('#E63946'),
            'RISCO CRÍTICO': colors.HexColor('#E63946'),
        }
        
        bg_color = risk_colors.get(level, colors.grey)
        
        result_table = Table(result_data, colWidths=[8.5*cm, 8.5*cm])
        result_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0A2647')),
            ('BACKGROUND', (0, 1), (-1, 1), bg_color),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('FONTSIZE', (0, 1), (-1, -1), 20),
            ('GRID', (0, 0), (-1, -1), 2, colors.HexColor('#144272')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 1), (-1, -1), 15),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 15),
        ]))
        
        story.append(result_table)
        story.append(Spacer(1, 1*cm))
        
        # ========== INTERPRETAÇÃO ==========
        story.append(Paragraph("3. INTERPRETAÇÃO DOS RESULTADOS", self.styles['Section']))
        story.append(Spacer(1, 0.3*cm))
        
        interpretation = data.get('interpretation', 'Interpretação não disponível.')
        story.append(Paragraph(interpretation, self.styles['Justified']))
        story.append(Spacer(1, 0.5*cm))
        
        # ========== DETALHAMENTO ==========
        if 'details' in data and data['details']:
            story.append(Paragraph("4. DETALHAMENTO DA AVALIAÇÃO", self.styles['Section']))
            story.append(Spacer(1, 0.3*cm))
            
            # Criar tabela com os detalhes
            detail_data = [['PARÂMETRO', 'VALOR/PONTUAÇÃO']]
            for key, value in data['details'].items():
                detail_data.append([key, str(value)])
            
            detail_table = Table(detail_data, colWidths=[10*cm, 7*cm])
            detail_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#144272')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 10),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#144272')),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F0F4F8')]),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('LEFTPADDING', (0, 0), (-1, -1), 10),
                ('TOPPADDING', (0, 0), (-1, -1), 6),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ]))
            
            story.append(detail_table)
            story.append(Spacer(1, 0.5*cm))
        
        # ========== RECOMENDAÇÕES ==========
        story.append(Paragraph("5. RECOMENDAÇÕES TÉCNICAS", self.styles['Section']))
        story.append(Spacer(1, 0.3*cm))
        
        recommendations = data.get('recommendations', 'Recomendações não disponíveis.')
        story.append(Paragraph(recommendations, self.styles['Justified']))
        story.append(Spacer(1, 1*cm))
        
        # ========== CONCLUSÃO ==========
        story.append(Paragraph("6. CONCLUSÃO", self.styles['Section']))
        story.append(Spacer(1, 0.3*cm))
        
        conclusion_text = f"""
        Conforme a avaliação ergonômica realizada através do método {data['method'].upper()}, 
        foi identificado <b>{level}</b> de desenvolvimento de lesões musculoesqueléticas relacionadas 
        ao trabalho. As recomendações apresentadas neste relatório devem ser implementadas conforme 
        o nível de prioridade indicado, visando a preservação da saúde e segurança do trabalhador, 
        em conformidade com as Normas Regulamentadoras aplicáveis, especialmente a NR-17 
        (Ergonomia) e demais legislações pertinentes.
        """
        
        story.append(Paragraph(conclusion_text, self.styles['Justified']))
        story.append(Spacer(1, 2*cm))
        
        # ========== ASSINATURA ==========
        story.append(Spacer(1, 2*cm))
        
        responsavel = data.get('responsavel_tecnico', 'Técnico Responsável')
        registro = data.get('registro_profissional', '')
        
        signature_line = "_______________________________________________"
        story.append(Paragraph(signature_line, self.styles['Normal']))
        story.append(Paragraph(f"<b>{responsavel}</b>", self.styles['Normal']))
        if registro:
            story.append(Paragraph(f"{registro}", self.styles['Normal']))
        story.append(Paragraph("Responsável Técnico", self.styles['Normal']))
        
        # ========== GERAR PDF ==========
        doc.build(story, onFirstPage=self._create_header_footer, 
                  onLaterPages=self._create_header_footer)
        
        print(f"✅ Relatório gerado com sucesso: {self.filename}")
        return self.filename
    
    def _get_methodology_text(self, method):
        """Retorna o texto de metodologia baseado no método"""
        
        methodologies = {
            'reba': """
                <b>REBA (Rapid Entire Body Assessment)</b> - Método desenvolvido por Hignett e McAtamney (2000) 
                para avaliação rápida de posturas de trabalho que envolvem o corpo inteiro. O método divide 
                o corpo em segmentos (Grupo A: pescoço, tronco e pernas; Grupo B: braços, antebraços e punhos) 
                e atribui pontuações baseadas em ângulos posturais. A pontuação final varia de 1 a 15, 
                indicando níveis de risco crescentes. É especialmente útil para avaliar posturas imprevisíveis, 
                como no setor de saúde e serviços.
            """,
            'rula': """
                <b>RULA (Rapid Upper Limb Assessment)</b> - Desenvolvido por McAtamney e Corlett (1993), 
                é um método de avaliação rápida focado nos membros superiores do corpo. Avalia a exposição 
                dos trabalhadores a fatores de risco que podem contribuir para distúrbios nos membros superiores. 
                O método considera posturas, força, atividade muscular e aplicação de carga sobre os membros 
                superiores. A pontuação final varia de 1 a 7, sendo particularmente útil para avaliar trabalhos 
                repetitivos e estáticos.
            """,
            'niosh': """
                <b>Equação NIOSH (National Institute for Occupational Safety and Health)</b> - Metodologia 
                publicada pelo NIOSH em 1981 e revisada em 1991, utilizada para avaliar tarefas de 
                levantamento manual de cargas. A equação calcula o Limite de Peso Recomendado (LPR) através 
                de seis multiplicadores: horizontal, vertical, distância, assimetria, frequência e qualidade 
                da pega. O Índice de Levantamento (IL) é calculado dividindo-se o peso real da carga pelo LPR, 
                indicando o nível de risco da tarefa.
            """,
            'couto': """
                <b>Checklist de Couto</b> - Método brasileiro desenvolvido pelo Prof. Hudson de Araújo Couto 
                para avaliação simplificada do risco de desenvolvimento de DORT/LER (Distúrbios Osteomusculares 
                Relacionados ao Trabalho / Lesões por Esforços Repetitivos). O método avalia sete fatores 
                principais: repetitividade, força, postura de ombro/braço, postura de punho, postura de mão/dedos, 
                fatores organizacionais e duração da exposição. É uma ferramenta prática e rápida para triagem 
                ergonômica em ambientes industriais brasileiros.
            """
        }
        
        return methodologies.get(method.lower(), "Metodologia não especificada.")


def main():
    """Função principal para geração de relatório via linha de comando"""
    
    if len(sys.argv) < 2:
        print("❌ Uso: python ergo_report_generator.py <arquivo_json_com_dados>")
        print("   Ou forneça os dados via stdin")
        return
    
    # Ler dados do arquivo JSON
    try:
        if sys.argv[1] == '-':
            # Ler do stdin
            data = json.load(sys.stdin)
        else:
            with open(sys.argv[1], 'r', encoding='utf-8') as f:
                data = json.load(f)
    except Exception as e:
        print(f"❌ Erro ao ler dados: {e}")
        return
    
    # Gerar relatório
    output_file = data.get('output_filename', 'relatorio_ergonomico.pdf')
    generator = ErgoReportGenerator(output_file)
    
    try:
        filename = generator.generate_report(data)
        print(f"✅ Relatório salvo em: {filename}")
    except Exception as e:
        print(f"❌ Erro ao gerar relatório: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
