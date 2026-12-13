"""橘子海 · 七组分类示例。需要 numpy、matplotlib。
运行 python -m analysis.visualize.examples.groups，生成两版示意图。
所有图使用同一批模拟数据。
"""
from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Wedge, PathPatch, Ellipse
from matplotlib.path import Path as Curve

from ..tangerine_sea import TEN, FILLS as FILL, LINES as EDGES, MARKERS as SHAPES, INK, SEQ

LETTERS = 'ABCDEFG'


def simulate(n=80, seed=239):
    """每组 n 个二维样本。按到原型中心的距离计算归一化分数。"""
    centers=np.array([[-2.6,.6],[.3,.05],[2.55,1.35],[.3,2.25],
                      [-1.45,-1.78],[1.84,-1.53],[-2.05,2.9]])
    rng=np.random.default_rng(seed)
    group=np.repeat(np.arange(7),n)
    noise=np.array([.95,.86,1.13,.88,1.05,1.06,.94])
    points=centers[group]+rng.normal(size=(len(group),2))*noise[group,None]
    logit=-np.sum((points[:,None,:]-centers[None,:,:])**2,axis=2)/(2*1.33**2)
    prob=np.exp(logit-logit.max(axis=1,keepdims=True))
    prob/=prob.sum(axis=1,keepdims=True)
    pred=prob.argmax(axis=1)
    conf=prob[np.arange(len(group)),group]
    tab=np.zeros((7,7),dtype=int)
    np.add.at(tab,(group,pred),1)
    assert np.all(tab.sum(axis=1)==n)
    return points,group,centers,conf,tab


def draw_points(a,x,g,centers,edge):
    for i in range(7):
        subset=x[g==i]
        a.add_patch(Ellipse(centers[i],2.95,2.95,facecolor=FILL[i],alpha=.18,edgecolor='none'))
        a.scatter(*subset.T,marker=SHAPES[i],fc=FILL[i],ec=edge[i],lw=.28,s=11,
                  alpha=.82,rasterized=False)
        a.text(*centers[i],LETTERS[i],ha='center',va='center',fontsize=7.5,weight='bold',
               bbox=dict(boxstyle='circle,pad=.17',fc='white',ec=edge[i],lw=.65),zorder=10)
    a.set(xticks=[-4,-2,0,2,4],yticks=[-4,-2,0,2,4],xlabel='Feature 1',ylabel='Feature 2')
    a.set_xlim(x[:,0].min()-.35,x[:,0].max()+.35)
    a.set_ylim(x[:,1].min()-.35,x[:,1].max()+.35)


def chord(a,tab,edge):
    """每条带的宽度正比于两方向错分数之和。色带按两端所属类别对半着色。"""
    counts=tab+tab.T
    np.fill_diagonal(counts,0)
    assert counts.sum()==2*(tab.sum()-tab.trace())
    order=[0,3,5,6,2,4,1]
    gap=3.5
    deg=(360-7*gap)/counts.sum()
    start=92.
    ends={}
    def pt(angle,r=1.):
        t=np.deg2rad(angle)
        return np.array([np.cos(t),np.sin(t)])*r
    for k,i in enumerate(order):
        first=start
        for j in (order[k+1:]+order[:k])[::-1]:
            nxt=start+counts[i,j]*deg
            ends[i,j]=(start,nxt)
            start=nxt
        a.add_patch(Wedge((0,0),1.065,first,start,width=.095,
                          facecolor=FILL[i],edgecolor=edge[i],linewidth=.36))
        a.text(*pt((first+start)/2,1.19),LETTERS[i],fontsize=7.5,ha='center',va='center',
               weight='bold')
        start+=gap
    # 两条三次 Bézier 曲线都按 t=0.5 分割，两组颜色在带内相遇。
    def half(u,v):
        p,q,r,s=pt(u,.948),pt(u,.28),pt(v,.28),pt(v,.948)
        return [(p+q)/2,(p+2*q+r)/4,(p+3*q+3*r+s)/8]
    def side(i,j):
        u,v=ends[i,j]
        w,z=ends[j,i]
        start=pt(u,.948)
        arc=[pt(t,.948) for t in np.linspace(u,v,17)[1:]]
        left=half(u,z)
        right=half(v,w)
        pts=[start,*arc,*right,left[-1],left[1],left[0],start,start]
        cmds=[1]+[2]*len(arc)+[4,4,4,2,4,4,4,79]
        a.add_patch(PathPatch(Curve(pts,cmds),fc=FILL[i],alpha=.69,ec='none'))
    for _,i,j in sorted([(counts[i,j],i,j) for i in range(7) for j in range(i) if counts[i,j]],reverse=True):
        side(i,j);side(j,i)
    a.set(aspect='equal',xlim=(-1.32,1.32),ylim=(-1.32,1.32))
    a.axis('off')


def rain(a,conf,g,edge):
    rng=np.random.default_rng(78)
    grid=np.linspace(0,1,220)
    for i in range(7):
        values=conf[g==i]
        density=sum(np.exp(-.5*((grid[:,None]-p)/.074)**2).sum(axis=1)
                    for p in (values,-values,2-values))
        w=.34*density/density.max()
        a.fill_betweenx(grid,i-.035-w,i-.035,fc=FILL[i],ec=edge[i],lw=.66)
        a.scatter(i+rng.uniform(.08,.36,len(values)),values,s=4.4,marker=SHAPES[i],
                  fc=FILL[i],ec=edge[i],lw=.21,alpha=.74)
        p,q,r=np.percentile(values,[25,50,75])
        a.plot([i,i],[p,r],color=edge[i],lw=2.12,solid_capstyle='round')
        a.scatter(i,q,s=12,fc='white',ec=edge[i],lw=.95,zorder=4)
    a.set(ylim=(-.03,1.035),xlim=(-.54,6.56),ylabel='True-class score',xlabel='True class')
    a.set_yticks([0,.25,.5,.75,1],['0','0.25','0.50','0.75','1'])
    a.set_xticks(range(7),list(LETTERS))


def matrix(fig,a,cb,tab,mini):
    scale=['white',TEN[0],TEN[7]] if mini else SEQ
    cm=LinearSegmentedColormap.from_list('sea',scale)
    im=a.imshow(tab,cmap=cm,vmin=0,vmax=tab.sum(axis=1).max(),interpolation='nearest')
    for j in range(6):
        a.axhline(j+.5,c='white',lw=.85)
        a.axvline(j+.5,c='white',lw=.85)
    for i,j in np.ndindex(tab.shape):
        v=tab[i,j]
        if not v:continue
        rgb=np.array(cm(im.norm(v))[:3])
        lum=np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4)@[.2126,.7152,.0722]
        a.text(j,i,str(v),color='white' if lum<.21 else INK,va='center',ha='center',
               fontsize=7,weight='bold' if i==j else 'normal')
    for s in a.spines.values():s.set_visible(False)
    a.set_xticks(range(7),list(LETTERS));a.set_yticks(range(7),list(LETTERS))
    a.tick_params(length=0)
    a.set(xlabel='Predicted class',ylabel='True class')
    bar=fig.colorbar(im,cax=cb,ticks=np.linspace(0,tab.sum(axis=1).max(),5))
    bar.outline.set_visible(False);bar.set_label('Count')


def demo(mini=False):
    Path("generated").mkdir(exist_ok=True)
    x,g,centers,conf,tab=simulate()
    edge=TEN[7:9]+(INK,)*5 if mini else EDGES
    rc={'font.family':'DejaVu Sans','font.size':7.6,'axes.spines.top':False,'axes.spines.right':False,
        'text.color':INK,'axes.labelcolor':INK,'axes.edgecolor':INK,'axes.linewidth':.49,
        'axes.labelpad':3,'xtick.color':INK,'ytick.color':INK,'xtick.labelsize':7,'ytick.labelsize':7,
        'xtick.major.width':.5,'ytick.major.width':.5,'xtick.major.size':2.1,'ytick.major.size':2.1,
        'figure.facecolor':'white','axes.facecolor':'white','svg.fonttype':'none','svg.hashsalt':'seven'}
    with mpl.rc_context(rc):
        fig=plt.figure(figsize=(180/25.4,158/25.4))
        for tx,ty,idx,title in [(.022,.956,'a','Feature space'),(.543,.956,'b','Pairwise errors'),
                                (.022,.489,'c','Score distributions'),(.543,.489,'d','Confusion matrix')]:
            fig.text(tx,ty,idx,weight='bold',size=11.7,va='center')
            fig.text(tx+.042,ty,title,weight='bold',size=9.2,va='center')
        draw_points(fig.add_axes([.092,.592,.386,.316]),x,g,centers,edge)
        chord(fig.add_axes([.558,.543,.385,.405]),tab,edge)
        rain(fig.add_axes([.092,.124,.386,.316]),conf,g,edge)
        matrix(fig,fig.add_axes([.603,.124,.277,.316]),fig.add_axes([.898,.124,.012,.316]),tab,mini)
        fig.text(.027,.024,'Simulated data',fontsize=7,weight='bold')
        fig.text(.973,.024,'80 samples per class     ·     Ribbon width = errors in both directions     ·     Blank cells = 0',
                 fontsize=6.6,ha='right')
        for ext in ['png','svg']:
            name='groups_compact' if mini else 'groups'
            fig.savefig(Path('generated') / (name+'.'+ext),dpi=450)
        plt.close(fig)
if __name__=='__main__':
    demo();demo(mini=True)
