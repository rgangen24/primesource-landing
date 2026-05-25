import os

path = 'src/components/FounderIntroduction.tsx'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace("import { Target, Zap, TrendingUp, ChevronRight } from 'lucide-react';", "import { Target, Zap } from 'lucide-react';")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
