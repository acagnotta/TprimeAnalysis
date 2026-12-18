import math

# PDF + alpha_s uncertainty with the Hessian prescription of PDF4LHC21 (arXiv:2203.05506, Sec. 6.3; same Hessian formula
# as PDF4LHC15, arXiv:1510.03865, Sec. 6.2, Eqs. 20 and 28), used by every postSelector (step 2, prefit of the Trota SFs).
# LHEPdfWeight of the Run 3 samples: NNPDF31_nnlo_as_0118_mc_hessian_pdfas (LHA IDs 325300-325402, ErrorType symmhessian+as),
# member 0 central value, 1-100 Hessian eigenvectors, 101-102 alpha_s(MZ) = 0.116, 0.120 (see PdfWeight_members in postselection.h).
# For every bin of every histogram, with h_k the bin predicted with member k and h_0 the nominal one:
#   PDF:     delta_pdf = sqrt( sum_{k=1..100} (h_k - h_0)^2 )                       (symmetric Hessian, 68% CL)
#   alpha_s: delta_as  = (h_102 - h_101) / 2 * 0.0010 / 0.002                        (PDF4LHC21: alpha_s(MZ) = 0.1180 +- 0.0010,
#                                                                                     the members are at +- 0.002)
#   total:   delta     = sqrt(delta_pdf^2 + delta_as^2),  up / down = h_0 +- delta
# The members are combined on the histograms, not event by event: the uncertainty of a bin comes from the bin predicted
# with every member. The histograms are normalized as the nominal one (sigma * 10**3 / ntot with the nominal sigma and
# sum of weights), so delta includes the change of the cross section (normalization) and of the acceptance.
PDF_N_EIGENVECTORS  = 100
PDF_ALPHAS_MEMBERS  = (101, 102)                            # alpha_s(MZ) = 0.116, 0.120
PDF_ALPHAS_SCALE    = 0.0010 / 0.002                        # PDF4LHC21 delta alpha_s / shift of the alpha_s members
PDF_TAGS            = ["member"+str(k) for k in range(1, PDF_N_EIGENVECTORS + len(PDF_ALPHAS_MEMBERS) + 1)]   # member1 ... member102


def vary_pdf(df):
    # one variation "pdf_total:member<k>" of the nominal PDF weight pdf_totalSF (= LHEPdfWeight[0]) for each member 1-102
    return df.Vary("pdf_totalSF", "PdfWeight_members(LHEPdfWeight)", variationTags=PDF_TAGS, variationName="pdf_total")


def pdf_hessian_updown(hnom, hmembers, name_up, name_down):
    # hnom: nominal histogram; hmembers: {k: histogram of member k} for k = 1..102, with the same normalization and the same
    # under/overflow treatment as hnom. Returns the up and down histograms (statistical errors of the nominal one).
    hup     = hnom.Clone(name_up)
    hdown   = hnom.Clone(name_down)
    hup.SetDirectory(0)                                     # owned by python, not by the output file (no double delete)
    hdown.SetDirectory(0)
    k_down, k_up = PDF_ALPHAS_MEMBERS
    for i in range(hnom.GetNbinsX() + 2):
        n0          = hnom.GetBinContent(i)
        dpdf2       = sum((hmembers[k].GetBinContent(i) - n0)**2 for k in range(1, PDF_N_EIGENVECTORS + 1))
        das         = PDF_ALPHAS_SCALE * (hmembers[k_up].GetBinContent(i) - hmembers[k_down].GetBinContent(i)) / 2.
        delta       = math.sqrt(dpdf2 + das**2)
        down        = n0 - delta
        if n0 > 0 and down < 0:                             # no negative prediction from a positive bin
            down    = 0.
        hup.SetBinContent(i, n0 + delta)
        hdown.SetBinContent(i, down)
    return hup, hdown
