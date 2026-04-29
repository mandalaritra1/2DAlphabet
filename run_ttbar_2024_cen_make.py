#!/usr/bin/env python3

import ROOT
ROOT.gSystem.Load("libHiggsAnalysisCombinedLimit")

from TwoDAlphabet.twoDalphabet import TwoDAlphabet
from TwoDAlphabet.alphawrap import BinnedDistribution, ParametricFunction

twoD = TwoDAlphabet(
    "ttbar2024_cen_fit",
    "ttbar_2024_cen_config.json",
    loadPrevious=False
)

# qcd_hists["Fail"] = data_Fail - TTbar_Fail
# qcd_hists["Pass"] = data_Pass - TTbar_Pass
qcd_hists = twoD.InitQCDHists()

print("QCD hist regions:", list(qcd_hists.keys()))

# Get binning from Fail region. Pass and Fail should have same binning.
binning_fail, _ = twoD.GetBinningFor("Fail")

# Free QCD fail-region bin parameters.
qcd_fail = BinnedDistribution(
    "QCD_Fail",
    qcd_hists["Fail"],
    binning_fail,
    constant=False
)

# First debug transfer function: flat pass/fail scale.
# Formula uses @0 as the first parameter.
rpf = ParametricFunction(
    "QCD_Rpf_flat",
    binning_fail,
    "@0",
    constraints={
        0: {"MIN": 0.0, "MAX": 10.0}
    }
)

# QCD pass prediction = QCD fail × Rpf
qcd_pass = qcd_fail.Multiply(
    "QCD_Pass_flat",
    rpf
)

twoD.AddAlphaObj("QCD", "Fail", qcd_fail, title="QCD")
twoD.AddAlphaObj("QCD", "Pass", qcd_pass, title="QCD")

# Combine requires integer process IDs:
# signal <= 0, backgrounds > 0.
twoD.ledger.df.loc[twoD.ledger.df["process"] == "TTbar", "combine_idx"] = 1
twoD.ledger.df.loc[twoD.ledger.df["process"] == "QCD", "combine_idx"] = 2

twoD.Save()

print("Saved ttbar2024_cen_fit with QCD fail/pass alpha objects.")
