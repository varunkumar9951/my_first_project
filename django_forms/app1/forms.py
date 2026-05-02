from django import forms

class StudentForm(forms.Form):
    Sid=forms.IntegerField(min_value=1,error_messages={'min_value':'Must be POSITIVE....',
                                                       'required':'this Sid field is required...'})
    name=forms.CharField(min_length=3,max_length=30,error_messages={'min_length':'Name must allow Atleast 3 characters......',
                                                                    'required':'this name field is required...'})
    email=forms.EmailField(error_messages={'invalid':'Enter Valid Email....',
                                           'required':'this email field is required...'})
    marks=forms.IntegerField(max_value=100,min_value=0,)
    phonenumber=forms.CharField(max_length=10,min_length=10,error_messages={'max_length':'phone number must be 10 numbers',
                                                                            'min_length': 'Phone number must be 10 digits',
                                                                            'required':'this phone number field is required...'})
   
    def clean_phonenumber(self):
        data = self.cleaned_data["phonenumber"]
        if not data.isdigit():
            raise forms.ValidationError("phonenumber must contain digits only") 
        return data  