# HUB 2.0 balance model, step 2. Weekly averages; numbers from docs/HUB2-BALANCE.md (drafts included).
W = 52 / 12  # weeks per month
LEVELS = [("Ұшқын", 0), ("Ізденуші", 150), ("Оқырман", 500), ("Талдаушы", 1200),
          ("Парасатты", 2500), ("Ойшыл", 4500), ("Көшбасшы", 8000)]
WEEK_BONUS = {0: 0, 1: 0, 2: 0, 3: 3, 4: 5, 5: 8, 6: 10, 7: 12}

def oqu(days, pages, books_per_month):
    xp = days * min(pages // 5, 30) + WEEK_BONUS[days]
    co = WEEK_BONUS[days]
    b = books_per_month / W
    xp += b * (20 + 10); co += b * (15 + 5)          # completed book + review (review <=1/week)
    return xp, co

def q(club_pm=0, big_pm=0):                            # Qatysu: per month counts
    c, g = club_pm / W, big_pm / W
    return c * 50 + g * 100, c * 30 + g * 60

def oi(thoughts_pw=0, replies_pw=0, oisaldy_pw=0, featured_pm=0):
    xp = min(thoughts_pw, 2) * 10 + min(replies_pw, 5) * 3 + min(oisaldy_pw * 3, 30) + featured_pm / W * 40
    co = min(thoughts_pw, 2) * 5 + featured_pm / W * 25
    return xp, co

def ules(algys_pw=0, paidaly_pw=0, feedback_pw=0, helped_pm=0, invites_pm=0):
    xp = min(algys_pw * 10, 30) + min(paidaly_pw * 5, 25) + feedback_pw * 10 + helped_pm / W * 20 + invites_pm / W * 50
    co = min(algys_pw * 10, 30) / 2 + min(paidaly_pw * 5, 25) * 0.4 + feedback_pw * 5 + helped_pm / W * 10 + invites_pm / W * 30
    return xp, co

def bastama(small_py=0, medium_py=0, large_py=0, proposed_pm=0, host_pw=0):
    xp = (small_py * 60 + medium_py * 150 + large_py * 300) / 52 + proposed_pm / W * 30 + min(host_pw, 1) * 25
    co = (small_py * 40 + medium_py * 100 + large_py * 200) / 52 + proposed_pm / W * 20 + min(host_pw, 1) * 15
    return xp, co

S = {
 "Обычный": dict(oqu=oqu(3, 15, 0.5), q=q(2, 0), oi=oi(), ules=ules(algys_pw=1/W, feedback_pw=1/W), b=bastama()),
 "Активный": dict(oqu=oqu(5, 30, 1), q=q(4, 1/3), oi=oi(1, 3, 3), ules=ules(1, 2, 1, 1, 1/3), b=bastama(small_py=1)),
 "Очень активный": dict(oqu=oqu(7, 50, 2), q=q(8, 1), oi=oi(2, 5, 10, 1), ules=ules(3, 5, 2, 2, 1), b=bastama(medium_py=2, proposed_pm=1)),
 "Очень активный + ведущий": dict(oqu=oqu(7, 50, 2), q=q(8, 1), oi=oi(2, 5, 10, 1), ules=ules(3, 5, 2, 2, 1), b=bastama(medium_py=2, proposed_pm=1, host_pw=1)),
 "Только читатель": dict(oqu=oqu(7, 30, 2), q=(0, 0), oi=(0, 0), ules=(0, 0), b=(0, 0)),
 "Только встречи": dict(oqu=(0, 0), q=q(4, 0), oi=(0, 0), ules=ules(feedback_pw=4/W), b=(0, 0)),
}
def fmt_t(weeks):
    if weeks <= 0: return "сразу"
    if weeks < 8: return f"{weeks:.0f} нед."
    m = weeks / W
    return f"{m:.0f} мес." if m < 24 else f"{m/12:.1f} г."
for name, c in S.items():
    xp = sum(v[0] for v in c.values()); co = sum(v[1] for v in c.values())
    share = {k: round(100 * v[0] / xp) for k, v in c.items()}
    print(f"\n## {name}: {xp:.0f} XP/нед, {co:.0f} коинов/нед | год: {xp*52:.0f} XP, {co*52:.0f} коинов")
    print("   доли XP:", share)
    print("   уровни:", "; ".join(f"{n} {fmt_t(t / xp)}" for n, t in LEVELS[1:]))
