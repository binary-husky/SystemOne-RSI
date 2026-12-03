"""Horizontal mean completion-time comparison, matching arXiv v2 Fig. 12."""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT=Path(__file__).parent
DATA=json.loads((ROOT/'means.json').read_text())['rows']
COLORS=['#eb6834','#8056b3']

for lang in ('zh','en'):
    title='平均完成用时（s，仅统计完成局）' if lang=='zh' else 'Mean completion time (s, completed episodes only)'
    fail='无完成记录 ×' if lang=='zh' else 'No completion ×'
    xlabel='平均完成用时（s）' if lang=='zh' else 'Mean completion time (s)'
    ylabel='对手' if lang=='zh' else 'Opponent'
    note='仅统计完成局；无完成记录时标为失败，不绘制数值柱。时间越短越好。' if lang=='zh' else 'Bars show means over completed episodes; no completion is marked Failed without a numerical bar. Lower is better.'
    plt.rcParams.update({'font.family':['Noto Sans CJK SC','DejaVu Sans'],'svg.fonttype':'none','font.size':13})
    fig,ax=plt.subplots(figsize=(11,4.8))
    fig.subplots_adjust(left=.155,right=.975,top=.84,bottom=.24)
    names=[r[0] for r in DATA]
    y=range(len(names))
    h=0.34
    for j,model in enumerate(('zzz-rsi-v2','zzz-rsi-v3')):
        vals=[r[j+1] for r in DATA]
        ys=[i+(-h/2 if j==0 else h/2) for i in y]
        for i,(val,yy) in enumerate(zip(vals,ys)):
            if val is None:
                ax.text(3,yy,fail,va='center',ha='left',fontsize=12.5,color='#b4442a')
            else:
                ax.barh(yy,val,height=h,color=COLORS[j],edgecolor='none',zorder=3)
                ax.text(val+5,yy,f'{val:.1f}',va='center',ha='left',fontsize=12.5,color='#344153',zorder=4)
    ax.set_yticks(list(y)); ax.set_yticklabels(names)
    ax.set_xlim(0,335); ax.set_ylim(len(names)-.55,-.55)
    ax.set_xlabel(xlabel,labelpad=8,fontsize=14)
    ax.set_ylabel(ylabel,labelpad=10,fontsize=14)
    ax.grid(axis='x',color='#e4e8ec',linewidth=.8,zorder=0)
    ax.set_axisbelow(True)
    for s in ('top','right','left'): ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color('#9aa4ae')
    ax.tick_params(axis='y',length=0)
    ax.tick_params(axis='x',colors='#4d5764')
    ax.legend([Rectangle((0,0),1,1,color=c) for c in COLORS],['zzz-rsi-v2','zzz-rsi-v3'],
              loc='lower right',bbox_to_anchor=(1.0,1.0),ncol=1,frameon=False,fontsize=12.5,
              handlelength=1.2,handleheight=1.2,borderaxespad=.1)
    ax.set_title(title,loc='left',fontsize=16,pad=14,color='#243449')
    fig.text(.155,.055,note,fontsize=11,color='#697582')
    for ext in ('svg','png'):
        fig.savefig(ROOT/f'controller_means_{lang}.{ext}',dpi=220,facecolor='white')
    plt.close(fig)
print('Rendered horizontal controller means (zh/en)')
