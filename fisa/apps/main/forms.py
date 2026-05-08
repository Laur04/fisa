from django import forms


class SPASSForm(forms.Form):
    acquired_wire = forms.BooleanField(label="Have the contents of a wire communication been acquired?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    acquired_radio = forms.BooleanField(label="Have the contents of a radio communication been acquired?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    attempt_acquired_other = forms.BooleanField(label="Has a person/persons installed or used a device in the United States for monitoring to acquire information from a source that is not wire or radio communication?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    device_type = forms.BooleanField(label="Is the acquiring, installed, or used device an electronic, mechanical, or other surveillance device?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    intentional = forms.BooleanField(label="Is the acquisition intentional?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    warrant_required = forms.BooleanField(label="Would a warrant be required for law enforcement purposes in these circumstances?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    acquisition_location_US = forms.BooleanField(label="Does the acquisition of these contents occur in the US?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    trespassers = forms.BooleanField(label="Does this acquisition include communications of computer trespassers that would be permissible under section 2511(2)(i) of title 18?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    US_located_S = forms.BooleanField(label="Is at least one sender located in the US?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    US_located_R = forms.BooleanField(label="Is at least one intended receiver located in the US?", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    US_person_S = forms.BooleanField(label="Is at least one sender a US person? **", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    US_person_R = forms.BooleanField(label="Is at least one intended receiver a US person? **", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    intentionally_targeted_S = forms.BooleanField(label="Was at least one sender intentionally targeted when acquiring the contents? **", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    intentionally_targeted_R = forms.BooleanField(label="Was at least one intended receiver intentionally targeted when acquiring the contents? **", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    expectation_privacy_S = forms.BooleanField(label="Does at least one sender have a reasonable expectation of privacy in these circumstances? **", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    expectation_privacy_R = forms.BooleanField(label="Does at least one intended receiver have a reasonable expectation of privacy in these circumstances? **", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    consent_S = forms.BooleanField(label="Do all senders consent to the acquisition of these contents? **", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
    consent_R = forms.BooleanField(label="Do all intended receivers consent to the acquisition of these contents? **", required=False, widget=forms.RadioSelect(choices=[(True, True), (False, False)]))
