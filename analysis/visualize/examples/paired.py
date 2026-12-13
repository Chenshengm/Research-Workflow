"""橘子海双组示例。运行 python -m analysis.visualize.examples.paired。

图 a、b 来自同一张模拟图。图 c、d 展示两种方法在不同噪声水平下的模拟得分。
"""
from pathlib import Path
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch, Rectangle
from ..tangerine_sea import SEA, SUN, INK, SUB, AXIS, LIGHT, WHITE, SEQ, colormap

diverging = colormap("diverging")
RC={'font.family':'DejaVu Sans','font.size':7.4,'text.color':INK,'axes.labelcolor':INK,
    'axes.linewidth':.53,'axes.edgecolor':AXIS,'axes.labelpad':3,
    'axes.spines.top':False,'axes.spines.right':False,'xtick.color':SUB,'ytick.color':SUB,
    'xtick.major.size':2.2,'ytick.major.size':2.2,'xtick.major.width':.55,'ytick.major.width':.55,
    'xtick.labelsize':6.8,'ytick.labelsize':6.8,'axes.facecolor':WHITE,'figure.facecolor':WHITE,
    'svg.fonttype':'none','svg.hashsalt':'tangerine-sea'}


def make_graph():
    # A 和 B 分别有 16 和 8 个节点。用相同的特征绘制矩阵、投影和相似度。
    xy=np.array([[.1,1.75],[.47,2.34],[1.24,2.61],[1.92,2.24],[2.62,2.5],
                 [.83,1.65],[1.54,1.51],[2.25,1.68],[.33,.87],[1.1,1.0],
                 [1.88,.82],[2.68,1.04],[.96,.23],[1.63,.07],[2.34,.24],[3.05,.45],
                 [3.22,1.8],[3.48,2.6],[4.36,2.48],[4.0,1.71],[4.84,1.59],
                 [3.49,1.02],[4.22,.75],[4.89,.45]])
    adj=np.linalg.norm(xy[:,None]-xy[None,:],axis=2)<1.06
    rng=np.random.default_rng(3320)
    group=np.arange(len(xy))>=16
    z=rng.normal(0,.62,size=(len(xy),16))
    z+=np.where(group[:,None],1.,-1.)*rng.normal(0,.37,size=(1,16))
    maps=[z]
    for _ in range(2):
        z=.48*z+.52*(adj@z)/adj.sum(axis=1,keepdims=True)
        maps.append(z)
    z=z-z.mean(axis=0)
    pc=z@np.linalg.svd(z,full_matrices=False)[2][:2].T
    if pc[group,0].mean()<0:pc[:,0]*=-1
    norm=z/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1e-9)
    return xy,adj,group,maps,pc,norm@norm.T


def make_scores():
    rng=np.random.default_rng(2026)
    levels=np.arange(0,41,10)
    # 每种方法在各噪声水平下模拟 80 次，维度为方法 x 噪声 x 重复。
    means=np.array([[79,72,62,51,41],[88,83,78,69,59]])/100
    prec=np.array([36,32,27,23,22])
    scores=rng.beta((means*prec)[...,None],((1-means)*prec)[...,None],size=(2,5,80))*100
    return levels,scores


def heading(fig,x,y,letter,title):
    fig.text(x,y,letter,weight='bold',size=11.5,va='center')
    fig.text(x+.037,y,title,weight='bold',size=8.8,va='center')


def pipeline(fig,graph):
    xy,adj,group,maps,pc,_=graph
    heading(fig,.022,.95,'a','Node representation')
    a=fig.add_axes([.027,.592,.275,.28])
    a.axis('off')
    a.set_aspect('equal')
    a.set(xlim=(-.15,5.16),ylim=(-.22,2.91))
    for i,j in zip(*np.where(np.triu(adj,1))):
        same=group[i]==group[j]
        a.plot(*xy[[i,j]].T,ls='-' if same else (0,(2.5,2.5)),
               lw=.83,color=(SUN if group[i] else SEA)[3] if same else AXIS,zorder=1)
    for q,pal,mark in [(False,SEA,'o'),(True,SUN,'s')]:
        a.scatter(*xy[group==q].T,s=62 if q else 74,marker=mark,fc=pal[2],
                  ec=pal[-1],lw=.72,zorder=3)
    for x,lab,pal,mark in [(.775,'Group A',SEA,'o'),(.884,'Group B',SUN,'s')]:
        a.scatter([x],[.951],transform=fig.transFigure,marker=mark,s=24,
                  ec=pal[-1],lw=.65,fc=pal[2],clip_on=False)
        fig.text(x+.014,.95,lab,va='center',fontsize=7.4)
    # 节点特征按输入、传播一步、传播两步依次叠放。
    for k,arr in enumerate(maps):
        h=fig.add_axes([.405+k*.033,.657-k*.028,.126,.232])
        h.imshow(arr,cmap=diverging,vmin=-1.25,vmax=1.25,interpolation='nearest',aspect='auto')
        h.set_xticks([]);h.set_yticks([])
        for s in h.spines.values():
            s.set_visible(True);s.set_color(WHITE);s.set_linewidth(1.1)
        for j in np.arange(.5,16):
            h.axvline(j,color=WHITE,lw=.16)
        for j in np.arange(.5,24):
            h.axhline(j,color=WHITE,lw=.16)
        if k==2:
            for bottom,height,pal in [(8/24,16/24,SEA),(0,8/24,SUN)]:
                h.add_patch(Rectangle((1.017,bottom),.048,height,fc=pal[2],ec='none',
                                     transform=h.transAxes,clip_on=False))
    c=fig.add_axes([.701,.606,.264,.267])
    c.set_xticks([]);c.set_yticks([])
    c.set(xlim=(pc[:,0].min()-.55,pc[:,0].max()+.55),
          ylim=(pc[:,1].min()-.58,pc[:,1].max()+.90))
    c.text(.99,.025,'PC1',transform=c.transAxes,ha='right',va='bottom',size=6.4,color=SUB)
    c.text(.02,.99,'PC2',transform=c.transAxes,ha='left',va='top',size=6.4,color=SUB)
    for q,pal,mark in [(False,SEA,'o'),(True,SUN,'s')]:
        pts=pc[group==q]
        vals,vecs=np.linalg.eigh(np.cov(pts.T))
        angle=np.degrees(np.arctan2(vecs[1,1],vecs[0,1]))
        for scale,fill in [(4.4,0),(3.0,1)]:
            c.add_patch(Ellipse(pts.mean(axis=0),*(scale*np.sqrt(vals[::-1])),
                                angle=angle,fc=pal[fill],ec='none',zorder=1))
        c.scatter(*pts.T,marker=mark,ec=pal[-1],fc=pal[2],lw=.55,s=16,zorder=4)
    for left,right in [(.312,.385),(.621,.683)]:
        fig.add_artist(FancyArrowPatch((left,.736),(right,.736),transform=fig.transFigure,
                       arrowstyle='-|>',lw=.88,color=SUB,mutation_scale=9))
    for x,label in [(.165,'Input graph'),(.503,'Node features'),(.833,'PCA projection')]:
        fig.text(x,.554,label,ha='center',size=8)


def similarity(fig,sim):
    heading(fig,.022,.47,'b','Cosine similarity')
    a=fig.add_axes([.076,.166,.203,.264])
    a.imshow(sim,cmap=diverging,interpolation='nearest',aspect='auto',vmin=-1,vmax=1)
    a.set_xticks([7.5,19.5],['A','B']);a.set_yticks([7.5,19.5],['A','B'])
    a.tick_params(length=0,pad=3)
    for s in a.spines.values():s.set_visible(False)
    a.axhline(15.5,c=WHITE,lw=1.1);a.axvline(15.5,c=WHITE,lw=1.1)
    a.set(xlabel='Node group',ylabel='Node group')
    cb=fig.colorbar(a.images[0],cax=fig.add_axes([.289,.166,.011,.264]),ticks=[-1,0,1])
    cb.outline.set_visible(False)


def ridges(fig,levels,runs):
    heading(fig,.358,.47,'c','M2 score distributions')
    a=fig.add_axes([.409,.166,.218,.264])
    x=np.linspace(0,100,400)
    for j,vals in enumerate(runs):
        # 核密度曲线采用同一带宽与纵向缩放。
        base=4-j
        z=np.exp(-.5*((x[None,:]-vals[:,None])/4.)**2).mean(axis=0)/np.sqrt(2*np.pi)/4
        line=SUN[-1] if not j else SEA[-1]
        fill=[SUN[2],SEA[1],SEA[2],SEQ[2],SEA[3]][j]
        a.fill_between(x,base,base+z*27,fc=fill,ec='none',zorder=2*j+1)
        a.plot(x,base+z*27,c=line,lw=.78,zorder=2*j+2)
        m=np.median(vals)
        a.plot([m,m],[base,base+np.interp(m,x,z)*27],c=INK,lw=.7,ls=(0,(2,1)),zorder=2*j+3)
    a.set(xlim=(0,100),ylim=(-.04,5.99),xticks=[0,25,50,75,100],xlabel='Score (%)',ylabel='Noise (%)')
    a.set_yticks(np.arange(5),levels[::-1])
    a.spines['left'].set_visible(False)
    a.tick_params(axis='y',length=0)


def curves(fig,levels,scores):
    heading(fig,.68,.47,'d','Noise sensitivity')
    a=fig.add_axes([.737,.166,.237,.264])
    for i,(pal,mark,style) in enumerate([(SEA,'o','-'),(SUN,'s','--')]):
        m=scores[i].mean(axis=1)
        sd=scores[i].std(axis=1,ddof=1)
        a.fill_between(levels,m-sd,m+sd,fc=pal[2],alpha=.36,ec='none')
        a.plot(levels,m,color=pal[-1],marker=mark,ls=style,lw=1.25,ms=4.2,
               mfc=pal[2],mew=.72,label=f'M{i+1}')
    a.set(xlim=(-2,42),ylim=(20,101),xticks=levels,yticks=[20,40,60,80,100],
          xlabel='Noise (%)',ylabel='Score (%)')
    a.legend(loc='lower left',frameon=False,handlelength=1.8,fontsize=6.6,
             borderaxespad=.3,handletextpad=.4,labelspacing=.4)


def main():
    Path("generated").mkdir(exist_ok=True)
    with mpl.rc_context(RC):
        fig=plt.figure(figsize=(180/25.4,138/25.4))
        graph=make_graph()
        levels,runs=make_scores()
        pipeline(fig,graph)
        similarity(fig,graph[-1])
        ridges(fig,levels,runs[1])
        curves(fig,levels,runs)
        fig.add_artist(plt.Line2D([.023,.975],[.061,.061],transform=fig.transFigure,lw=.6,color=LIGHT))
        fig.text(.023,.028,'Simulated data',weight='bold',fontsize=6.7,color=SUB)
        fig.text(.975,.028,'c   Dashed lines show medians       d   Mean ± 1 SD, n = 80',ha='right',fontsize=6.7,color=SUB)
        for ext in ['png','svg']:
            fig.savefig(Path('generated') / ('paired.'+ext),dpi=450)
        plt.close(fig)


if __name__=='__main__':
    main()
