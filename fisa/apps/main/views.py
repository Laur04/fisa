import requests

from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import SPASSForm



SPASS_string = """
begin_problem(FISA).

list_of_descriptions.
name({*FISA: Electronic Surveillance Definition*}).
author({*Lauren Delwiche, Sherrie Feng, and Shyla Summers*}).
status(unsatisfiable).
description({*Modeling the definition for electronic surveillance under FISA.*}).
end_of_list.

list_of_symbols.
% ,contents, device, event, receiver/s, sender/s, user/s
functions[(C, 0), (D, 0), (E, 0), (R, 0), (S, 0), (U, 0)].
predicates[(electronic_surveillance, 1), (acquired_wire, 1), (acquired_radio, 1), (attempt_acquired_other, 1), (type, 1), (warrant_required, 1), (US_person, 1), (US_located, 1), (intentionally_targeted, 1), (expectation_privacy, 1), (consent, 1), (acquisition_location_US, 1), (trespassers, 1), (intentional, 1)].
end_of_list.

list_of_formulae(axioms).
% Axiom for (1)
formula(forall([contents, device, event, receiver, sender],
    implies(
        and(
            or(
                acquired_wire(contents),
                acquired_radio(contents)),
            and(type(device),
                and(warrant_required(event),
                    or(
                        and(US_person(receiver),
                            and(US_located(receiver),
                                and(intentionally_targeted(receiver),
                                    expectation_privacy(receiver)))),
                        and(US_person(sender),
                            and(US_located(sender),
                                and(intentionally_targeted(sender),
                                    expectation_privacy(sender)))))))),
        electronic_surveillance(event)))).

% Axiom for (2)
formula(forall([contents, device, event, receiver, sender],
    implies(
        and(acquired_wire(contents),
            and(type(device),
                and(
                    or(
                        and(US_person(receiver),
                            and(US_located(receiver),
                            and(intentionally_targeted(receiver),
                            expectation_privacy(receiver)))),
                        and(US_person(sender),
                            and(US_located(sender),
                            and(intentionally_targeted(sender),
                            expectation_privacy(sender))))),
                    and(not(consent(sender)),
                        and(not(consent(receiver)),
                            and(acquisition_location_US(event),
                                and(not(trespassers(event)),
                                        warrant_required(event)))))))),
    electronic_surveillance(event)))).

% Axiom for (3)
 formula(forall([contents, device, event, receiver, sender],
    implies(
        and(intentional(event),
            and(acquired_radio(contents),
                and(type(device),
                    and(US_located(receiver),
                        and(warrant_required(event),
                            and(US_located(sender),
                                and(not(expectation_privacy(sender)),
                                   not(expectation_privacy(receiver))))))))),
    electronic_surveillance(event)))).

% Axiom for (4)
formula(forall([contents, device, event, user],
    implies(
            and(attempt_acquired_other(contents),
                and(type(device),
                    and(warrant_required(event),
                        and(not(expectation_privacy(user)),
                               warrant_required(event))))),
    electronic_surveillance(event)))).

% The Situation
**********************************
end_of_list.

list_of_formulae(conjectures).
formula(electronic_surveillance(E)).
end_of_list.

end_problem.

"""

def index(request):

    form = SPASSForm()
    spass_output = ""

    if request.method == "POST":
        form = SPASSForm(request.POST)
        if form.is_valid():
            string_to_add = ""

            if form.cleaned_data["acquired_wire"]:
                string_to_add += "formula(acquired_wire(C)).\n"
            else:
                string_to_add += "formula(not(acquired_wire(C))).\n"

            if form.cleaned_data["acquired_radio"]:
                string_to_add += "formula(acquired_radio(C)).\n"
            else:
                string_to_add += "formula(not(acquired_radio(C))).\n"

            if form.cleaned_data["attempt_acquired_other"]:
                string_to_add += "formula(attempt_acquired_other(C)).\n"
            else:
                string_to_add += "formula(not(attempt_acquired_other(C))).\n"

            if form.cleaned_data["device_type"]:
                string_to_add += "formula(type(D)).\n"
            else:
                string_to_add += "formula(not(type(D))).\n"

            if form.cleaned_data["intentional"]:
                string_to_add += "formula(intentional(E)).\n"
            else:
                string_to_add += "formula(not(intentional(E))).\n"

            if form.cleaned_data["warrant_required"]:
                string_to_add += "formula(warrant_required(E)).\n"
            else:
                string_to_add += "formula(not(warrant_required(E))).\n"

            if form.cleaned_data["acquisition_location_US"]:
                string_to_add += "formula(acquisition_location_US(E)).\n"
            else:
                string_to_add += "formula(not(acquisition_location_US(E))).\n"

            if form.cleaned_data["trespassers"]:
                string_to_add += "formula(trespassers(E)).\n"
            else:
                string_to_add += "formula(not(trespassers(E))).\n"

            if form.cleaned_data["US_located_S"]:
                string_to_add += "formula(US_located(S)).\n"
            else:
                string_to_add += "formula(not(US_located(S))).\n"

            if form.cleaned_data["US_located_R"]:
                string_to_add += "formula(US_located(R)).\n"
            else:
                string_to_add += "formula(not(US_located(R))).\n"

            if form.cleaned_data["US_person_S"]:
                string_to_add += "formula(US_person(S)).\n"
            else:
                string_to_add += "formula(not(US_person(S))).\n"

            if form.cleaned_data["US_person_R"]:
                string_to_add += "formula(US_person(R)).\n"
            else:
                string_to_add += "formula(not(US_person(R))).\n"

            if form.cleaned_data["intentionally_targeted_S"]:
                string_to_add += "formula(intentionally_targeted(S)).\n"
            else:
                string_to_add += "formula(not(intentionally_targeted(S))).\n"

            if form.cleaned_data["intentionally_targeted_R"]:
                string_to_add += "formula(intentionally_targeted(R)).\n"
            else:
                string_to_add += "formula(not(intentionally_targeted(R))).\n"

            if form.cleaned_data["expectation_privacy_S"]:
                string_to_add += "formula(expectation_privacy(S)).\n"
            else:
                string_to_add += "formula(not(expectation_privacy(S))).\n"

            if form.cleaned_data["expectation_privacy_R"]:
                string_to_add += "formula(expectation_privacy(R)).\n"
            else:
                string_to_add += "formula(not(expectation_privacy(R))).\n"

            if form.cleaned_data["consent_S"]:
                string_to_add += "formula(consent(S)).\n"
            else:
                string_to_add += "formula(not(consent(S))).\n"

            if form.cleaned_data["consent_R"]:
                string_to_add += "formula(consent(R)).\n"
            else:
                string_to_add += "formula(not(consent(R))).\n"

            spass = requests.post("https://webspass.spass-prover.org/cgi-bin/webspass", data={
                "application": "SPASS",
                "textinput": SPASS_string.replace("**********************************", string_to_add),
            }, timeout=7).text

            if "SPASS beiseite: Proof found." in spass:
                spass_output = "Digital Survellance"
            elif"Completion found." in spass:
                spass_output = "Nope! Not Digital Survellance"
            else:
                spass_output = "Timeout from SPASS, please try again"

    return render(request, "main.html", context={"form": form, "spass_output": spass_output})
