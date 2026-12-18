#!/usr/bin/env python3
"""Mathorisms: convert any saying to an illustrative math breakdown.

Python 3.9+, standard library only.
Examples:
  python mathorisms_engine.py "A chain is only as strong as its weakest link"
  python mathorisms_engine.py --interactive
  python mathorisms_engine.py --input sayings.txt --output mathorisms.md
  python mathorisms_engine.py --input README.md --output mathorisms.md
  python mathorisms_engine.py "Art is what you can get away with" --modulus 7

No mathematical formula can be uniquely inferred from every natural-language
saying. Known patterns receive tailored models; unknown sayings receive a
clearly marked generic decision model, not a fabricated proof.
"""
import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Model:
    formula: str
    variables: tuple
    example: str
    value: float
    scale: int
    interpretation: str
    confidence: str = 'pattern-based'

# Formula examples are calculated from fixed, disclosed illustrative inputs.
MODELS = [
 (r'weakest link', Model('S_chain = min(S_1, ..., S_n)', ('S_i: strength of link i',), 'min(8, 5, 7) = 5',5,1,'A series chain is constrained by its weakest link.')),
 (r'stitch in time|better safe than sorry', Model('Savings = C_late - C_early',('C_late: delayed cost','C_early: preventive cost'),'9 - 1 = 8',8,1,'Early action can avoid greater future costs.')),
 (r'bird in the hand',Model('U_certain > p * U_uncertain',('p: probability of the uncertain outcome',),'1 > 0.4 * 2 = 0.8',0.8,10,'A certain smaller reward may outweigh an uncertain larger one.')),
 (r'absence makes the heart',Model('F(t) = F_0 + k*t',('F_0: initial fondness','k: assumed growth rate','t: separation time'),'5 + 0.2 * 10 = 7',7,1,'Fondness rises only under an assumed positive growth rate.')),
 (r'art is what you can get away with',Model('V = C * A * (1 - R)',('C: novelty','A: audience acceptance (0..1)','R: resistance (0..1)'),'8 * 0.75 * (1 - 0.2) = 4.8',4.8,10,'Reception can depend on novelty, acceptance and resistance, not moral permission.')),
 (r'road less traveled|road less travelled',Model('D = (p*B - C) - U_common',('p: probability of success','B: success benefit','C: route cost','U_common: common-route utility'),'0.7 * 12 - 2 - 5 = 1.4',1.4,10,'An uncommon choice can have different expected utility; it need not be better.')),
 (r'drown a man without a raft',Model('Safety_margin = support_available - support_required',('support_available: resources provided','support_required: resources needed'),'9 - 6 = 3',3,1,'Support should meet the burden imposed.')),
 (r'actions speak louder',Model('Evidence_gap = E_action - E_words',('E_action: evidence from behavior','E_words: evidence from claims'),'8 - 3 = 5',5,1,'Observed conduct can be more informative than promises.')),
 (r'anything that can go wrong',Model('P(any failure) = 1 - (1-p)^n',('p: per-opportunity failure probability','n: independent opportunities'),'1 - (1 - 0.2)^2 = 0.36',0.36,100,'Repeated independent opportunities increase the chance of at least one failure.')),
 (r'watched pot',Model('t_boil = energy_needed / heating_power',('energy_needed: heat input','heating_power: rate of input'),'600 / 100 = 6',6,1,'Observation alone does not change heating physics.')),
 (r'one clock|two clocks',Model('disagreement = abs(t_1 - t_2)',('t_1, t_2: clock readings',),'abs(10 - 8) = 2',2,1,'Two conflicting readings do not identify which clock is correct.')),
 (r'eggs in one basket',Model('Concentration = sum(w_i^2)',('w_i: portfolio weight of asset i',),'0.5^2 + 0.5^2 = 0.5',0.5,10,'Concentrating holdings can increase exposure to common shocks.')),
 (r'beginning.*ending|good beginning',Model('P(success) = P_base + start_effect',('P_base: baseline success chance','start_effect: assumed improvement'),'0.4 + 0.2 = 0.6',0.6,10,'A strong start may increase success chances.')),
 (r'better late than never',Model('Delta U = U_late - U_never',('U_late: value of delayed action','U_never: value of inaction'),'5 - 0 = 5',5,1,'Useful delayed action can outperform inaction.')),
 (r'ask and it shall|ask.*given',Model('Delta P = P(reply|ask) - P(reply|silent)',('P: conditional response probability',),'0.7 - 0.2 = 0.5',0.5,10,'A request may improve chances of a response without guaranteeing one.')),
 (r'can conceal a question',Model('I_visible = I_total - I_hidden',('I: relevant information',),'10 - 3 = 7',7,1,'Unasked questions can hide relevant information.')),
 (r'cannot repair what pride',Model('Repair = min(effort, acknowledgement)',('effort: work invested','acknowledgement: willingness to recognize the issue'),'min(8, 3) = 3',3,1,'Repair requires both effort and acknowledgement.')),
 (r'is a bridge only if',Model('Connection = capacity * utilization',('capacity: available connection','utilization: fraction used'),'8 * 0.5 = 4',4,1,'An available opportunity requires use to become effective.')),
 (r'should be tested before',Model('Reliability = passed_tests / total_tests',('passed_tests: successful trials','total_tests: all trials'),'8 / 10 = 0.8',0.8,10,'Observed testing provides a basis for trust.')),
 (r'loses its value when measured only in coins',Model('Total_value = market_value + nonmarket_value',('market_value: financial component','nonmarket_value: other benefits'),'3 + 5 = 8',8,1,'Price may omit nonfinancial value.')),
 (r'leaves footprints',Model('Trace = actions * trace_rate',('trace_rate: observable effect per action',),'8 * 0.5 = 4',4,1,'Actions can leave observable consequences.')),
 (r'finds a shortcut',Model('Time_saved = standard_time - shortcut_time',('standard_time: ordinary duration','shortcut_time: alternative duration'),'10 - 6 = 4',4,1,'Shortcuts may save time but have other costs.')),
 (r'makes a poor compass',Model('Signal_quality = signal / (signal + interference)',('signal: useful evidence','interference: bias or fear'),'6 / (6 + 4) = 0.6',0.6,10,'Bias can degrade decision quality.')),
 (r'no substitute for knowing when to stop',Model('Net_gain = benefit - excess_cost',('benefit: positive outcome','excess_cost: cost of overdoing it'),'8 - 5 = 3',3,1,'Stopping rules can prevent diminishing returns.')),
 (r'not improved by making it louder',Model('Delta quality from volume alone = 0',('quality: merit independent of volume',),'0 = 0',0,1,'Volume alone is not evidence of quality.')),
 (r'may begin as a whisper and end as a rule',Model('Influence = initial_reach * amplification',('initial_reach: early audience','amplification: spread multiplier'),'2 * 4 = 8',8,1,'An idea can spread into a norm.')),
]
FALLBACK = Model('Net_utility = expected_benefit - expected_cost',('expected_benefit: assumed positive consequences','expected_cost: assumed negative consequences'),'8 - 3 = 5',5,1,'Generic decision-utility analogy; no unique formula can be derived from this saying.','generic fallback')
LEXICONS = (
 {'harm','fear','danger','risk','failure','kill','drown','wrath','crime','wrong','doubt','storm','loss','burn','weak','nothing'},
 {'help','support','give','good','trust','friends','love','care','together','wisdom','kind','better','safe','balance','raft'},
 {'need','necessary','necessity','must','only','without','time','work','cost','price','limit','required','prepared','worth'},
)

def model_for(saying):
    for pattern, model in MODELS:
        if re.search(pattern,saying,re.IGNORECASE):
            return model
    return FALLBACK

def hsn(saying):
    words = re.findall(r'[a-z]+',saying.lower())
    return tuple(min(9,sum(w in lex for w in words)) for lex in LEXICONS)

def fmt(n):
    return str(int(n)) if float(n).is_integer() else f'{n:.8g}'

def breakdown(saying,modulus=9,weights=(1,2,3)):
    model=model_for(saying)
    h,s,n=hsn(saying)
    q=sum(a*b for a,b in zip((h,s,n),weights))
    encoded=round(model.value*model.scale)
    return f'''## {saying}

### 1. Regular Mathematics

**Model:** `{model.formula}`

**Variables:**
{chr(10).join('- '+v for v in model.variables)}

**Worked example (assumed values):** `{model.example}`

**Interpretation:** {model.interpretation}

**Model selection:** {model.confidence}.

### 2. Zero Circle Mathematics

Provisional reduction: `ZC(x) = x mod {modulus}`.

The result is scaled by `{model.scale}` before reduction to retain decimal precision.

- Mathematical output: `{fmt(model.value)}`
- Encoded integer: `{fmt(model.value)} × {model.scale} = {encoded}`
- **Zero Circle equivalent:** `ZC({encoded}) = {encoded} mod {modulus} = {encoded%modulus}`

### 3. HSN Quantitative Engine

Provisional exact-keyword scoring: H = harm-prevention, S = support, N = necessity, each capped at 9.

- `HSN = ({h}, {s}, {n})`
- `q = {weights[0]}×{h} + {weights[1]}×{s} + {weights[2]}×{n} = {q}`
- **HSN Zero Circle:** `ZC(q) = {q} mod {modulus} = {q%modulus}`

### 4. Combined Result

| Measure | Value |
|---|---|
| Regular mathematical model | `{model.formula}` |
| Illustrative output | `{fmt(model.value)}` |
| Zero Circle residue | `{encoded%modulus}` |
| HSN (H, S, N) | `({h}, {s}, {n})` |
| HSN Zero Circle residue | `{q%modulus}` |

> **Limitations:** This is an illustrative mathematical analogy, not proof of the saying. The HSN vocabulary and modulo-{modulus} Zero Circle system are provisional. A zero keyword score does not mean the saying lacks meaning.
'''

def read_sayings(path):
    content=Path(path).read_text(encoding='utf-8-sig')
    sayings=[]
    for line in content.splitlines():
        line=line.strip()
        if not line or line.startswith('#') or line.lower() in ('<br>','&lt;br&gt;') or line.startswith('<!--'):
            continue
        line=re.sub(r'^[-*+]\s+','',line)
        line=re.sub(r'^\d+[.)]\s+','',line)
        if line:
            sayings.append(line)
    return sayings

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('saying',nargs='*',help='A saying to convert (quote if it has spaces)')
    p.add_argument('-i','--input',help='Read one saying per line from TXT or Markdown')
    p.add_argument('-o','--output',help='Write Markdown to this file')
    p.add_argument('--interactive',action='store_true',help='Enter sayings one at a time; blank line exits')
    p.add_argument('--modulus',type=int,default=9,help='Zero Circle modulus, 2..99 (default: 9)')
    p.add_argument('--weights',type=int,nargs=3,metavar=('H','S','N'),default=(1,2,3),help='HSN weights (default: 1 2 3)')
    args=p.parse_args(argv)
    if not 2<=args.modulus<=99:p.error('--modulus must be between 2 and 99')
    if any(abs(w)>1000 for w in args.weights):p.error('weights must be between -1000 and 1000')
    sayings=[]
    if args.input:
        try:sayings.extend(read_sayings(args.input))
        except OSError as e:p.error(str(e))
    if args.saying:sayings.append(' '.join(args.saying).strip())
    if args.interactive or not sayings:
        print('Enter an aphorism, idiom or adage. Empty line to finish.',file=sys.stderr)
        while True:
            try:s=input('Saying: ').strip()
            except EOFError:break
            if not s:break
            sayings.append(s)
    if not sayings:p.error('no sayings supplied')
    markdown='# Mathorisms: Mathematical Breakdown\n\n'+ '\n---\n\n'.join(breakdown(s,args.modulus,args.weights) for s in sayings)+'\n'
    if args.output:
        try:Path(args.output).write_text(markdown,encoding='utf-8')
        except OSError as e:p.error(str(e))
        print(f'Wrote {len(sayings)} saying(s) to {args.output}')
    else:print(markdown)

if __name__=='__main__':main()
