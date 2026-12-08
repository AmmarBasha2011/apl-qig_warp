"""مولّد تلقائياً — مكتبة qig_warp لـ APL.

مكتبة qig_warp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qig_warp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QIG_WARP_FUNCS = {
    "قيج_وارب_اوتو_بروب_نتيجة": "qig_warp.auto.ProbeResult",
    "قيج_وارب_اوتو_بلان": "qig_warp.auto.plan",
    "قيج_وارب_اوتو_ديسكوفير": "qig_warp.auto.discover",
    "قيج_وارب_اوتو_ديسكوفيريد_كونستانتس": "qig_warp.auto.DiscoveredConstants",
    "قيج_وارب_اوتو_كروس_كونستانت_كونسيستينسي": "qig_warp.auto.cross_constant_consistency",
    "قيج_وارب_اوتو_نافيجات": "qig_warp.auto.navigate",
    "قيج_وارب_اوتو_نافيجاتيون_بلان": "qig_warp.auto.NavigationPlan",
    "قيج_وارب_اوتو_نافيجاتيون_نتيجة": "qig_warp.auto.NavigationResult",
    "قيج_وارب_اوتو_وبسيرف": "qig_warp.auto.observe",
    "قيج_وارب_اوتو_وبسيرف_سكرينينج": "qig_warp.auto.observe_screening",
    "قيج_وارب_باونداري_باونداري_ديسيسيون": "qig_warp.boundary.BoundaryDecision",
    "قيج_وارب_باونداري_باونداري_شرط": "qig_warp.boundary.BoundaryCondition",
    "قيج_وارب_باونداري_ديستانك_شيلس_بك": "qig_warp.boundary.distance_shells_pbc",
    "قيج_وارب_باونداري_ديستانك_شيلس_وبك": "qig_warp.boundary.distance_shells_obc",
    "قيج_وارب_باونداري_ريكوميند_باونداري": "qig_warp.boundary.recommend_boundary",
    "قيج_وارب_باونداري_وبسيرفابل_كلاس": "qig_warp.boundary.ObservableClass",
    "قيج_وارب_باونداري_يفالوات_ريسولوتيون": "qig_warp.boundary.evaluate_resolution",
    "قيج_وارب_بريدج_بريديكت_تاو": "qig_warp.bridge.predict_tau",
    "قيج_وارب_بريدج_بريديكت_رونتيم": "qig_warp.bridge.predict_runtime",
    "قيج_وارب_بريدج_بريديكت_كوست_راتيو": "qig_warp.bridge.predict_cost_ratio",
    "قيج_وارب_بريدج_بودجيت_سويب": "qig_warp.bridge.budget_sweep",
    "قيج_وارب_بريدج_فاليدات_بريدج_لاو": "qig_warp.bridge.validate_bridge_law",
    "قيج_وارب_بريدج_كوست_بريديكتيون": "qig_warp.bridge.CostPrediction",
    "قيج_وارب_دمرج_تشي_سيرتيفيد_أدنى": "qig_warp.dmrg.chi_certified_min",
    "قيج_وارب_دمرج_دمرج_توليرانك": "qig_warp.dmrg.dmrg_tolerance",
    "قيج_وارب_دمرج_ريكومينديد_تشي": "qig_warp.dmrg.recommended_chi",
    "قيج_وارب_ريجيم_ريجيم": "qig_warp.regime.Regime",
    "قيج_وارب_ريجيم_ريجيم_كونستانتس": "qig_warp.regime.RegimeConstants",
    "قيج_وارب_ريجيم_ريجيم_كونستانتس_2": "qig_warp.regime.regime_constants",
    "قيج_وارب_ريجيم_كلاسيفي_ريجيم": "qig_warp.regime.classify_regime",
    "قيج_وارب_سكرينينج_ادابتيف_شيل_يكسبانسيون": "qig_warp.screening.adaptive_shell_expansion",
    "قيج_وارب_سكرينينج_برون_سيتيس": "qig_warp.screening.prune_sites",
    "قيج_وارب_سكرينينج_برونينج_نتيجة": "qig_warp.screening.PruningResult",
    "قيج_وارب_سكرينينج_ريكونستروكت_فول_بروفيل": "qig_warp.screening.reconstruct_full_profile",
    "قيج_وارب_سكرينينج_سكرينينج_جات_سيل": "qig_warp.screening.ScreeningGateCell",
    "قيج_وارب_سكرينينج_سكرينينج_كوتوف": "qig_warp.screening.screening_cutoff",
    "قيج_وارب_سكرينينج_سكرينينج_يكويفالينك_جات": "qig_warp.screening.screening_equivalence_gate",
    "قيج_وارب_سكرينينج_سكرينينج_يكويفالينك_نتيجة": "qig_warp.screening.ScreeningEquivalenceResult",
    "قيج_وارب_سكرينينج_سيليكت_اوديت_سيتيس": "qig_warp.screening.select_audit_sites",
    "قيج_وارب_سكرينينج_شيل_باونداري_ويغت": "qig_warp.screening.shell_boundary_weight",
    "قيج_وارب_سكرينينج_فاليدات_برونينج": "qig_warp.screening.validate_pruning",
    "قيج_وارب_سكرينينج_مانهاتان_ديستانك_بك": "qig_warp.screening.manhattan_distance_pbc",
    "قيج_وارب_كونفيرجينك_إيقاف_ديسيسيون": "qig_warp.convergence.StopDecision",
    "قيج_وارب_كونفيرجينك_انديرسون_مارجينال_جين": "qig_warp.convergence.anderson_marginal_gain",
    "قيج_وارب_كونفيرجينك_انديرسون_وفيرلاب": "qig_warp.convergence.anderson_overlap",
    "قيج_وارب_كونفيرجينك_تشيك_ديسكريميناتيون": "qig_warp.convergence.check_discrimination",
    "قيج_وارب_كونفيرجينك_تشيك_ديمينيشينج_ريتورنس": "qig_warp.convergence.check_diminishing_returns",
    "قيج_وارب_كونفيرجينك_تشيك_سي_ستابيليزيد": "qig_warp.convergence.check_ci_stabilized",
    "قيج_وارب_كونفيرجينك_جد_يرلي_إيقاف_بوينت": "qig_warp.convergence.find_early_stop_point",
    "قيج_وارب_كونفيرجينك_ديكلين_مودال_كونفيرم": "qig_warp.convergence.decline_modal_confirm",
    "قيج_وارب_كونفيرجينك_مودال_كونفيرم_ديسيسيون": "qig_warp.convergence.ModalConfirmDecision",
    "قيج_وارب_لاوس_بريديكت_ترانسيتيون_كوست": "qig_warp.laws.predict_transition_cost",
    "قيج_وارب_لاوس_فينيت_حجم_يكسترابولات": "qig_warp.laws.finite_size_extrapolate",
    "قيج_وارب_ميموري_باسين": "qig_warp.memory.Basin",
    "قيج_وارب_ميموري_نافيجاتيون_ميموري": "qig_warp.memory.NavigationMemory",
    "قيج_وارب_ميموري_نافيجاتيون_ميموري_ديكي_كل": "qig_warp.memory.NavigationMemory.decay_all",
    "قيج_وارب_ميموري_نافيجاتيون_ميموري_ريكال": "qig_warp.memory.NavigationMemory.recall",
    "قيج_وارب_ميموري_نافيجاتيون_ميموري_ستور": "qig_warp.memory.NavigationMemory.store",
    "قيج_وارب_ميموري_نافيجاتيون_ميموري_كاليبرات_بريدج": "qig_warp.memory.NavigationMemory.calibrate_bridge",
    "قيج_وارب_ميموري_نافيجاتيون_ميموري_كاليبرات_سكرينينج": "qig_warp.memory.NavigationMemory.calibrate_screening",
    "قيج_وارب_نافيجاتيون_روليس": "qig_warp.NavigationRules",
    "قيج_وارب_وارب_بوبل": "qig_warp.WarpBubble",
    "قيج_وارب_وارب_بوبل_ادابتيف_برون": "qig_warp.WarpBubble.adaptive_prune",
    "قيج_وارب_وارب_بوبل_اوتو": "qig_warp.WarpBubble.auto",
    "قيج_وارب_وارب_بوبل_برون": "qig_warp.WarpBubble.prune",
    "قيج_وارب_وارب_بوبل_بريديكت_رونتيم": "qig_warp.WarpBubble.predict_runtime",
    "قيج_وارب_وارب_بوبل_بريديكت_كوست": "qig_warp.WarpBubble.predict_cost",
    "قيج_وارب_وارب_بوبل_بودجيت": "qig_warp.WarpBubble.budget",
    "قيج_وارب_وارب_بوبل_جلب_اوديت_سيتيس": "qig_warp.WarpBubble.get_audit_sites",
    "قيج_وارب_وارب_بوبل_جينيرال": "qig_warp.WarpBubble.general",
    "قيج_وارب_وارب_بوبل_دمرج_توليرانك": "qig_warp.WarpBubble.dmrg_tolerance",
    "قيج_وارب_وارب_بوبل_ريكوميند_باونداري": "qig_warp.WarpBubble.recommend_boundary",
    "قيج_وارب_وارب_بوبل_ريكومينديد_تشي": "qig_warp.WarpBubble.recommended_chi",
    "قيج_وارب_وارب_بوبل_سجل_اوديت": "qig_warp.WarpBubble.log_audit",
    "قيج_وارب_وارب_بوبل_سجل_كروس_فاليداتيون": "qig_warp.WarpBubble.log_cross_validation",
    "قيج_وارب_وارب_بوبل_سوماري": "qig_warp.WarpBubble.summary",
    "قيج_وارب_وارب_بوبل_شاولد_إيقاف": "qig_warp.WarpBubble.should_stop",
    "قيج_وارب_وارب_بوبل_قيج_ريجيم": "qig_warp.WarpBubble.qig_regime",
    "قيج_وارب_وارب_بوبل_قيج_فروزين": "qig_warp.WarpBubble.qig_frozen",
    "قيج_وارب_وارب_بوبل_كاليبرات": "qig_warp.WarpBubble.calibrate",
    "قيج_وارب_وارب_بوبل_نافيجات": "qig_warp.WarpBubble.navigate",
    "قيج_وارب_وارب_بوبل_وبسيرف": "qig_warp.WarpBubble.observe",
    "قيج_وارب_ورمهول_إلى_سيمبليكس": "qig_warp.wormhole.to_simplex",
    "قيج_وارب_ورمهول_ورمهول_ذاكرة_مؤقتة": "qig_warp.wormhole.WormholeCache",
    "قيج_وارب_ورمهول_ورمهول_ذاكرة_مؤقتة_أدرج": "qig_warp.wormhole.WormholeCache.insert",
    "قيج_وارب_ورمهول_ورمهول_ذاكرة_مؤقتة_إحصاءات": "qig_warp.wormhole.WormholeCache.stats",
    "قيج_وارب_ورمهول_ورمهول_ذاكرة_مؤقتة_ريفيسيونس": "qig_warp.wormhole.WormholeCache.revisions",
    "قيج_وارب_ورمهول_ورمهول_ذاكرة_مؤقتة_ستور": "qig_warp.wormhole.WormholeCache.store",
    "قيج_وارب_ورمهول_ورمهول_ذاكرة_مؤقتة_قسّم_دينسيتي": "qig_warp.wormhole.WormholeCache.partition_density",
    "قيج_وارب_ورمهول_ورمهول_ذاكرة_مؤقتة_كويري": "qig_warp.wormhole.WormholeCache.query",
    "قيج_وارب_ورمهول_ورمهول_ذاكرة_مؤقتة_نافيجات": "qig_warp.wormhole.WormholeCache.navigate",
    "قيج_وارب_ورمهول_ورمهول_ذاكرة_مؤقتة_يفيكت_ريفيسيون": "qig_warp.wormhole.WormholeCache.evict_revision",
    "قيج_وارب_يفيسينسي_ريكومينديد_وبيراتينج_بوينت": "qig_warp.efficiency.recommended_operating_point",
    "قيج_وارب_يفيسينسي_يفيسينسي_بوينت": "qig_warp.efficiency.EfficiencyPoint",
    "قيج_وارب_يفيسينسي_يفيسينسي_طبّق": "qig_warp.efficiency.efficiency_map",
}

QIG_WARP_CONSTS = {
    "قيج_وارب_H_MAX_INFO_PER_JOULE": "qig_warp.H_MAX_INFO_PER_JOULE",
    "قيج_وارب_H_MAX_كاوبلينج": "qig_warp.H_MAX_COUPLING",
    "قيج_وارب_H_MAX_كومبوت_PER_JOULE": "qig_warp.H_MAX_COMPUTE_PER_JOULE",
    "قيج_وارب_OMEGA_J_MIN": "qig_warp.OMEGA_J_MIN",
    "قيج_وارب_OMEGA_بريفاكتور": "qig_warp.OMEGA_PREFACTOR",
    "قيج_وارب_OMEGA_يكسبونينت": "qig_warp.OMEGA_EXPONENT",
    "قيج_وارب_OMEGA_يكسبونينت_STAT_ERR": "qig_warp.OMEGA_EXPONENT_STAT_ERR",
    "قيج_وارب_OMEGA_يكسبونينت_SYST_ERR": "qig_warp.OMEGA_EXPONENT_SYST_ERR",
    "قيج_وارب_PHI_INV": "qig_warp.PHI_INV",
    "قيج_وارب_انديرسون_ALPHA": "qig_warp.ANDERSON_ALPHA",
    "قيج_وارب_بريدج_CI_HIGH": "qig_warp.BRIDGE_CI_HIGH",
    "قيج_وارب_بريدج_CI_LOW": "qig_warp.BRIDGE_CI_LOW",
    "قيج_وارب_بريدج_OMEGA_J_MIN": "qig_warp.bridge.OMEGA_J_MIN",
    "قيج_وارب_بريدج_OMEGA_بريفاكتور": "qig_warp.bridge.OMEGA_PREFACTOR",
    "قيج_وارب_بريدج_OMEGA_يكسبونينت": "qig_warp.bridge.OMEGA_EXPONENT",
    "قيج_وارب_بريدج_OMEGA_يكسبونينت_STAT_ERR": "qig_warp.bridge.OMEGA_EXPONENT_STAT_ERR",
    "قيج_وارب_بريدج_OMEGA_يكسبونينت_SYST_ERR": "qig_warp.bridge.OMEGA_EXPONENT_SYST_ERR",
    "قيج_وارب_بريدج_بريدج_CI_HIGH": "qig_warp.bridge.BRIDGE_CI_HIGH",
    "قيج_وارب_بريدج_بريدج_CI_LOW": "qig_warp.bridge.BRIDGE_CI_LOW",
    "قيج_وارب_بريدج_بريدج_بريفاكتور": "qig_warp.bridge.BRIDGE_PREFACTOR",
    "قيج_وارب_بريدج_بريدج_بريفاكتور_ديسكريت": "qig_warp.bridge.BRIDGE_PREFACTOR_DISCRETE",
    "قيج_وارب_بريدج_بريدج_يكسبونينت": "qig_warp.bridge.BRIDGE_EXPONENT",
    "قيج_وارب_بريدج_بريدج_يكسبونينت_ديسكريت": "qig_warp.bridge.BRIDGE_EXPONENT_DISCRETE",
    "قيج_وارب_بريدج_بريفاكتور": "qig_warp.BRIDGE_PREFACTOR",
    "قيج_وارب_بريدج_يكسبونينت": "qig_warp.BRIDGE_EXPONENT",
    "قيج_وارب_ديكلين_MODAL_كونفيرم_مارجين": "qig_warp.DECLINE_MODAL_CONFIRM_MARGIN",
    "قيج_وارب_ريجيم_كريتيكال_RATIO_1D": "qig_warp.regime.CRITICAL_RATIO_1D",
    "قيج_وارب_ريجيم_كريتيكال_RATIO_2D": "qig_warp.regime.CRITICAL_RATIO_2D",
    "قيج_وارب_سكرينينج_AUDIT_EVERY_N_RUNS": "qig_warp.screening.AUDIT_EVERY_N_RUNS",
    "قيج_وارب_سكرينينج_AUDIT_N_SITES": "qig_warp.screening.AUDIT_N_SITES",
    "قيج_وارب_سكرينينج_PHI_INV": "qig_warp.screening.PHI_INV",
    "قيج_وارب_كريتيكال_RATIO_1D": "qig_warp.CRITICAL_RATIO_1D",
    "قيج_وارب_كريتيكال_RATIO_2D": "qig_warp.CRITICAL_RATIO_2D",
    "قيج_وارب_كونفيرجينك_انديرسون_ALPHA": "qig_warp.convergence.ANDERSON_ALPHA",
    "قيج_وارب_كونفيرجينك_انديرسون_ينتيرسيبت": "qig_warp.convergence.ANDERSON_INTERCEPT",
    "قيج_وارب_كونفيرجينك_ديكلين_MODAL_كونفيرم_مارجين": "qig_warp.convergence.DECLINE_MODAL_CONFIRM_MARGIN",
    "قيج_وارب_لامبدا0_REL_ERR_بوينتويس": "qig_warp.LAMBDA0_REL_ERR_POINTWISE",
    "قيج_وارب_لامبدا0_REL_ERR_ينفاريانت": "qig_warp.LAMBDA0_REL_ERR_INVARIANT",
    "قيج_وارب_ميموري_بريسيسيون_ويغت": "qig_warp.memory.PRECESSION_WEIGHT",
    "قيج_وارب_ميموري_نافيجاتيون_ميموري_DECAY_عامل": "qig_warp.memory.NavigationMemory.DECAY_FACTOR",
    "قيج_وارب_ورمهول_جيوميتري_باكيند": "qig_warp.wormhole.GEOMETRY_BACKEND",
    "قيج_وارب_يفيسينسي_H_MAX_INFO_PER_JOULE": "qig_warp.efficiency.H_MAX_INFO_PER_JOULE",
    "قيج_وارب_يفيسينسي_H_MAX_كاوبلينج": "qig_warp.efficiency.H_MAX_COUPLING",
    "قيج_وارب_يفيسينسي_H_MAX_كومبوت_PER_JOULE": "qig_warp.efficiency.H_MAX_COMPUTE_PER_JOULE",
    "قيج_وارب_يفيسينسي_لامبدا0_REL_ERR_بوينتويس": "qig_warp.efficiency.LAMBDA0_REL_ERR_POINTWISE",
    "قيج_وارب_يفيسينسي_لامبدا0_REL_ERR_ينفاريانت": "qig_warp.efficiency.LAMBDA0_REL_ERR_INVARIANT",
}

IMPORT_MODULES = ['qig_warp', 'qig_warp.auto', 'qig_warp.boundary', 'qig_warp.bridge', 'qig_warp.convergence', 'qig_warp.dmrg', 'qig_warp.efficiency', 'qig_warp.laws', 'qig_warp.memory', 'qig_warp.regime', 'qig_warp.screening', 'qig_warp.wormhole']
IMPORT_CHECK = r"(?<![\w.])(?:qig_warp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QIG_WARP_HELP = [
    "# qig_warp - مكتبة qig_warp للغة APL",
]

_QIG_WARP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qig_warp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QIG_WARP_CONSTS:
        return QIG_WARP_CONSTS[word]
    if word in QIG_WARP_FUNCS:
        return QIG_WARP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QIG_WARP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QIG_WARP_TOKEN.sub(_qig_warp_replace, text)
