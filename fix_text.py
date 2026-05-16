from pathlib import Path
replacements = {
    'index.html': {
        'alt="Decora??o de festa Vanusa Festas"': 'alt="Decoração de festa Vanusa Festas"',
    },
    'resume.html': {
        'href="resume.html">Forma??o</a>': 'href="resume.html">Formação</a>',
        'Minha forma??o e carreira': 'Minha formação e carreira',
        'Descubra como meu curso no Uniceub e minha experi?ncia empreendedora se conectam.': 'Descubra como meu curso no Uniceub e minha experiência empreendedora se conectam.',
        'Ci?ncia da Computa??o no Uniceub': 'Ciência da Computação no Uniceub',
        's?lidas': 'sólidas',
        'l?gica': 'lógica',
        'programa??o': 'programação',
        'experi?ncia': 'experiência',
        'solu??es': 'soluções',
        'precis?o': 'precisão',
        'Principais ?reas': 'Principais áreas',
        'Bancos de dados e an?lise de dados': 'Bancos de dados e análise de dados',
        'Trabalho em equipe e projetos pr?ticos': 'Trabalho em equipe e projetos práticos',
        'propriet?ria': 'proprietária',
        'organiza??o': 'organização',
        'gest?o': 'gestão',
        'solu??es digitais': 'soluções digitais',
        'desenvolvimento web, l?gica de programa??o e an?lise de dados.': 'desenvolvimento web, lógica de programação e análise de dados.',
        'Comunica??o': 'Comunicação',
        'Organiza??o': 'Organização',
        'Integra??o de ferramentas': 'Integração de ferramentas',
    },
    'projects.html': {
        'Eventos e decora??o': 'Eventos e decoração',
        'href="resume.html">Forma??o</a>': 'href="resume.html">Formação</a>',
        'Uma empresa dedicada a transformar cada evento em uma experi?ncia inesquec?vel.': 'Uma empresa dedicada a transformar cada evento em uma experiência inesquecível.',
        'Eventos personalizadas': 'Eventos personalizados',
        'decora??o, ambienta??o e atendimento completo.': 'decoração, ambientação e atendimento completo.',
        'Organiza??o eficiente': 'Organização eficiente',
        'execu??o': 'execução',
        'impec?vel': 'impecável',
        'voc? informada': 'você informada',
        'Decora??o Vanusa Festas': 'Decoração Vanusa Festas',
        'Decora??o encantadora': 'Decoração encantadora',
        'Cada detalhe ? planejado': 'Cada detalhe é planejado',
        'Eventos com prop?sito': 'Eventos com propósito',
        'servi?o': 'serviço',
        'solu??es completas': 'soluções completas',
    },
    'contact.html': {
        'href="resume.html">Forma??o</a>': 'href="resume.html">Formação</a>',
        'formul?rio': 'formulário',
    }
}
for filename, mapping in replacements.items():
    path = Path(filename)
    if not path.exists():
        raise FileNotFoundError(filename)
    text = path.read_text(encoding='utf-8', errors='replace')
    for old, new in mapping.items():
        text = text.replace(old, new)
    path.write_text(text, encoding='utf-8')
    print(f'Updated {filename}')
