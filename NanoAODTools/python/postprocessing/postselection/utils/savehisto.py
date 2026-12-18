import ROOT
from PhysicsTools.NanoAODTools.postprocessing.postselection.utils.merge_UnOvFlow import merge_UnOvFlow
from PhysicsTools.NanoAODTools.postprocessing.postselection.utils.pdfweights import PDF_TAGS, pdf_hessian_updown

def savehisto(d, dict_h, regions_def, var, s_cut, outfile_dict, variations, do_variations, ntot_events):
    # dict_h[d.label][s.label][reg][var]: booked histograms (RResultMap of the variations if do_variations)
    # MC histograms are normalized to sigma*10**3/ntot_events[d.label][s.label]
    if do_variations and "pdf_total" in variations and variations.index("nominal") > variations.index("pdf_total"):
        raise ValueError("savehisto: 'nominal' must come before 'pdf_total' in variations (pdf_total uses the normalized nominal histogram)")
    histo = {reg: {v._name: ROOT.TH1D(v._name+"_"+reg+"_"+s_cut," ;"+v._title+"", v._nbins, v._xmin, v._xmax) for v in var} for reg in regions_def.keys()}
    isMC=True
    if "Data" in d.label: isMC = False
    if hasattr(d, "components"):
        s_list = d.components
    else:
        s_list = [d]

    for s in s_list:
        outfile_path    = outfile_dict[s.label]
        outfile         = ROOT.TFile.Open(outfile_path, "RECREATE")
        for n, vari in enumerate(variations):
            for reg in regions_def.keys():
                for v in var:
                    if "SFbtag" in v._name: continue
                    if v._MConly and not isMC:
                        continue
                    else:
                        # da capire come fare il getvalue e dividere le variazioni
                        if isMC:
                            if do_variations:
                                if vari=='nominal':
                                    h1 = dict_h[d.label][s.label][reg][v._name]["nominal"]
                                    h1.SetName(h1.GetName()+"_nominal")
                                    if not v._noUnOvFlowbin:
                                        merge_UnOvFlow(h1)
                                    if isMC:
                                        h1.Scale(s.sigma*10**3/ntot_events[d.label][s.label])
                                    histo_name = h1.GetName()
                                    if "nominal" not in histo_name : h1.SetName(histo_name+"_nominal")
                                    outfile.cd()
                                    h1.Write()
                                elif vari=="pdf_total":
                                    # Hessian PDF+alpha_s (PDF4LHC21), bin by bin from the 102 members "pdf_total:member<k>"
                                    # (utils/pdfweights.py). hnom is already merged and normalized: "nominal" is processed first.
                                    hnom = dict_h[d.label][s.label][reg][v._name]["nominal"]
                                    hmembers = {k: dict_h[d.label][s.label][reg][v._name]["pdf_total:"+tag] for k, tag in enumerate(PDF_TAGS, start=1)}
                                    for hm in hmembers.values():
                                        if not v._noUnOvFlowbin:
                                            merge_UnOvFlow(hm)
                                        hm.Scale(s.sigma*10**3/ntot_events[d.label][s.label])
                                    hup, hdown = pdf_hessian_updown(hnom, hmembers, v._name+"_"+reg+"_pdf_total_up", v._name+"_"+reg+"_pdf_total_down")
                                    outfile.cd()
                                    hup.Write()
                                    hdown.Write()
                                elif vari=="QCDScale":
                                    # envelope of the 6 coherent scale variations (all the events with the same weight),
                                    # bin by bin: up = highest prediction, down = lowest prediction
                                    hvars = [dict_h[d.label][s.label][reg][v._name][str(k)] for k in dict_h[d.label][s.label][reg][v._name].GetKeys() if str(k).startswith("QCDScale:")]
                                    for hv in hvars:
                                        if not v._noUnOvFlowbin:
                                            merge_UnOvFlow(hv)
                                    hup = hvars[0].Clone(v._name+"_"+reg+"_QCDScale_up")
                                    hdown = hvars[0].Clone(v._name+"_"+reg+"_QCDScale_down")
                                    hup.SetDirectory(0)         # owned by python, not by the output file (no double delete)
                                    hdown.SetDirectory(0)
                                    for i in range(hup.GetNbinsX()+2):
                                        hmax = max(hvars, key=lambda hv: hv.GetBinContent(i))
                                        hmin = min(hvars, key=lambda hv: hv.GetBinContent(i))
                                        hup.SetBinContent(i, hmax.GetBinContent(i))
                                        hup.SetBinError(i, hmax.GetBinError(i))
                                        hdown.SetBinContent(i, hmin.GetBinContent(i))
                                        hdown.SetBinError(i, hmin.GetBinError(i))
                                    for h1 in (hup, hdown):
                                        h1.Scale(s.sigma*10**3/ntot_events[d.label][s.label])
                                        outfile.cd()
                                        h1.Write()
                                else:
                                    for var_type in ['up', 'down']:
                                        if f"{vari}:{var_type}" not in dict_h[d.label][s.label][reg][v._name].GetKeys():
                                            continue
                                        h1 = dict_h[d.label][s.label][reg][v._name][vari+":"+var_type]
                                        # h1.SetName(h1.GetName()+"_"+vari+var_type.capitalize())
                                        histo_name = h1.GetName()
                                        if vari+"_"+var_type not in histo_name:
                                            h1.SetName(h1.GetName()+"_"+vari+"_"+var_type)
                                        if not v._noUnOvFlowbin:
                                            merge_UnOvFlow(h1)

                                        if isMC:
                                            h1.Scale(s.sigma*10**3/ntot_events[d.label][s.label])
                                        outfile.cd()
                                        h1.Write()
                            else:
                                histo[reg][v._name] = dict_h[d.label][s.label][reg][v._name].GetValue()
                                if not v._noUnOvFlowbin:
                                    merge_UnOvFlow(histo[reg][v._name])
                                if isMC:
                                    histo[reg][v._name].Scale(s.sigma*10**3/ntot_events[d.label][s.label])
                                outfile.cd()
                                histo[reg][v._name].Write()
                        else:
                            histo[reg][v._name] = dict_h[d.label][s.label][reg][v._name].GetValue()
                            if not v._noUnOvFlowbin:
                                merge_UnOvFlow(histo[reg][v._name])
                            if isMC:
                                histo[reg][v._name].Scale(s.sigma*10**3/ntot_events[d.label][s.label])
                            outfile.cd()
                            histo[reg][v._name].Write()
        outfile.Close()
