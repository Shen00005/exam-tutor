# Where the red pen goes. Each mark: (word I say when it appears, page, line height or None, text on the page or a rectangle, shape, which match)
# shape: o = circle, u = underline, b = box
def T(cue, p, y, what, s="o", n=0): return (cue, p, y, what, s, n)
QPOS = {"1.1": (1, "Donner le coefficient de corr"), "1.2": (1, "Donner deux m"), "1.3": (1, "Dans la commande"), "1.4": (1, "Tester la significativit"), "1.5": (1, "Justifier graphiquement"),
 "1.6": (2, "Selon les deux tests"), "1.7": (2, "Que peut-ton dire"), "1.8": (2, "Pourquoi le coefficient"), "1.9": (2, "aliser un tester"), "1.10": (2, "Donner une valeur"), "1.11": (2, "Proposer une m"),
 "2.1": (3, "Donner une diff"), "2.2": (3, "Dans quelle mesure"), "2.3": (3, "Dans le r"), "2.4": (3, "Pourquoi les trois"), "2.5": (3, "Donner le pourcentage"), "2.6": (3, "Justifier le choix"),
 "3.7": (4, "Pourquoi on a pr"), "3.8": (4, "Donner deux significations"), "3.9": (4, "Donner le coefficient de corr"), "3.10": (4, "la carte factorielle")}
PROD, TEMPS, SATIS = (447, 643, 519, 662), (327, 668, 450, 689), (448, 705, 558, 722)
TABLE, FIG1, FIG2, BOX = (37, 49, 338, 110), (305, 46, 560, 231), (305, 250, 560, 465), (361, 355, 568, 522)
MARKS = {
"1.1": {0: [T("row Y",5,98,"Y"), T("column X one",5,58,"X1"), T("You read",5,98,"0.92")]},
"1.3": {0: [T("F value",5,288,"F value","u"), T("observed",5,299,"197.87")], 1: [T("mean square of the regression",5,299,"174620",n=1), T("mean square of the residuals",5,307,"882")], 3: [T("p value",5,299,"<2.2e-16")]},
"1.4": {0: [T("slope",5,188,"data_RL$X1","u")], 1: [T("estimate",5,188,"2.51"), T("standard error",5,188,"0.18"), T("degrees",5,198,"38")], 3: [T("fourteen",5,188,"14.07"), T("reject",5,188,"< 2e-16")],
        4: [T("intercept",5,178,"(Intercept)","u"), T("Five point",5,178,"5.54"), T("bigger",5,178,"2.46e-06")]},
"1.5": {0: [T("figure one",5,None,FIG1,"b"), T("red line",5,None,(351,122,536,140))], 1: [T("Rainbow",5,338,"Rainbow test","u")], 2: [T("zero point seven five",5,359,"p-value=0.75")]},
"1.6": {0: [T("two tests",5,381,"ks.test(reg$fitted.values, pnorm)","u"), T("disagree",5,453,"ks.test(Res","u")], 1: [T("standard normal",5,381,"pnorm"), T("ninety",5,None,(360,183,536,197)), T("rejects",5,411,"p-value < 2.2e-16")],
        2: [T("mean and",5,453,"mean = mean(Res)"), T("p value",5,493,"p-value = 0.585")], 3: [T("Look at the code",5,381,"reg$fitted.values"), T("fitted values",5,443,"reg$fitted.values"), T("Q Q plot",5,None,FIG2,"b"), T("follow the line",5,None,(359,306,533,398))]},
"1.7": {0: [T("test for it",5,535,"Non-constant Variance Score Test","u")], 1: [T("p value",5,555,"p = 0.01693")]},
"1.8": {0: [T("Simple model",5,218,"0.8389"), T("Multiple model",5,621,"0.9842")], 2: [T("zero point eight three",5,228,"0.8347"), T("zero point nine eight",5,631,"0.9829")]},
"1.9": {0: [T("all the slopes",5,571,"X1"), T("all the slopes",5,581,"X2"), T("all the slopes",5,591,"X3")], 1: [T("Fisher",5,641,"F-statistic","u"), T("three.",5,641,"3 and 36 DF")], 3: [T("Seven hundred",5,641,"748.7"), T("reject",5,651,"< 2.2e-16")]},
"1.10": {0: [T("Estimate column",5,551,"Estimate","u"), T("equation",5,561,"48.44"), T("equation",5,571,"2.40"), T("minus sign",5,581,"-1.17"), T("minus sign",5,591,"4.32")], 1: [T("replace",2,None,"= 51"), T("replace",2,None,"= 26"), T("replace",2,None,"= 10")]},
"1.11": {3: [T("p values",5,571,"< 2e-16"), T("p values",5,581,"7.12e-13"), T("p values",5,591,"< 2e-16")]},
"2.2": {0: [T("sector",3,None,"Le secteur d","u"), T("cloud service",3,None,"Le service cloud","u"), T("exactly",6,None,TABLE,"b")], 1: [T("p value",6,143,"p-value = 1")]},
"2.3": {0: [T("variance percent column",6,167,"variance.percent","u"), T("first eigenvalue",6,175,"0.0012146791"), T("sum of",6,183,"0.0004807530"), T("sum of",6,191,"0.0002385174")], 2: [T("sixty three",6,175,"62.80821")]},
"2.4": {0: [T("four by four",6,None,TABLE,"b")], 1: [T("three axes",6,191,"100.00000")]},
"2.5": {0: [T("first two",6,175,"62.80821"), T("first two",6,183,"24.85861"), T("cumulative",6,183,"87.66683")]},
"2.6": {0: [T("eighty seven",6,183,"87.66683")], 1: [T("sixty three",6,175,"62.80821"), T("twenty five",6,183,"24.85861"), T("twelve",6,191,"12.33317")],
        2: [T("cos squared",6,218,"row$cos2","u"), T("cos squared",6,303,"col$cos2","u"), T("data analysis",6,317,"0.026"), T("data analysis",6,317,"0.446")], 3: [T("twenty five",6,183,"24.85861")]},
"3.7": {0: [T("Percent",4,None,"(%)"), T("milliseconds",4,None,"(ms)"), T("percent.",4,None,"(%)",n=1), T("box plot",6,None,BOX,"b"), T("response time",6,None,(456,396,496,436))]},
"3.8": {0: [T("second eigenvalue",6,452,"0.28"), T("axis two",6,542,"0.28")], 1: [T("squared correlations",6,749,"0.44"), T("squared correlations",6,758,"0.20"), T("squared correlations",6,767,"-0.20"), T("nine percent",6,542,"9.29")]},
"3.9": {0: [T("minus zero",6,758,"-0.97"), T("square root",6,452,"2.69")], 1: [T("row two",6,492,"[2,]"), T("minus zero",6,492,"-0.5921")]},
"3.10": {0: [T("ninety nine",6,542,"99.09")], 1: [T("a third",6,698,"29.87"), T("a third",6,707,"35.05"), T("a third",6,716,"35.08"), T("On the right",6,None,PROD), T("On the right",6,None,SATIS), T("On the left",6,None,TEMPS), T("Axis two",6,698,"70.13")],
         2: [T("opposite directions",6,None,SATIS), T("opposite directions",6,None,TEMPS)], 3: [T("Development",6,None,(447,735,557,751)), T("H R",6,None,(332,729,362,746)), T("Marketing",6,None,(404,598,464,619)), T("Support",6,None,(455,686,505,704))]},
}
_doc = None
def doc():
    global _doc
    if _doc is None:
        import os, pymupdf; _doc = pymupdf.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "exam.pdf"))
    return _doc
def find(p, y, what, n):
    if not isinstance(what, str): return [float(v) for v in what]
    hits = [r for r in doc()[p - 1].search_for(what) if y is None or abs(r.y0 - y) < 4]
    if len(hits) <= n: raise ValueError(f"not on page {p} at {y}: {what}")
    return [round(v, 1) for v in hits[n]]
def resolve(say, marks):
    out = []
    for cue, p, y, what, s, n in marks:
        if cue not in say: raise ValueError(f"cue not spoken: {cue}")
        out.append(dict(f=round(say.index(cue) / len(say), 3), p=p, r=find(p, y, what, n), s=s))
    return sorted(out, key=lambda m: m["f"])
def question(id):
    p, t = QPOS[id]; r = find(p, None, t, 0); return dict(p=p, r=[r[0] - 16, r[1], 560, r[3]])
