from django.http import HttpResponse
from django.shortcuts import render 

def index(request):
   return render(request,"index.html")

def analyze(request):
    djtext=(request.GET.get('text','default'))
    removepunc=(request.GET.get('removepunc','off'))
    upper=(request.GET.get('upper','off'))
    newline=(request.GET.get('newline','off'))
    extraspaceremover=(request.GET.get('extraspaceremover','off'))
    
    if removepunc == "on":
        punctation = ''' ! [ ] () {} = ; : ' " / ,<> @ # $ % ^ & * ~ '''
        analyzed = ""
        for char in djtext:
            if char not in punctation:
                analyzed = analyzed+char
        params={'purpose':'removed punctation','analyzed_text':analyzed}
        
        return render("request","analyze.html",params)
    
    elif( upper=="on"):
        analyzed=""
        for char in djtext:
            analyzed=analyzed+char.upper()
        params={'purpose':'Your text in upper case ','analyzed_text':analyzed}
    
        return render("request","analyze.html",params)
    
    elif(newline =="on"):
        analyzed=""
        for char in djtext:
            if char != "\n":
                analyzed=analyzed+char
        params={'purpose':'Your text in new line ','analyzed_text':analyzed}
        return render("request","analyze.html",params)
    
    elif(extraspaceremover=="on"):
        analyzed = ""
        for index, char in enumerate(djtext):
            if not(djtext[index] == " " and djtext[index+1]==" "):
                analyzed = analyzed + char

        params = {'purpose': 'Removed NewLines', 'analyzed_text': analyzed}

        # Analyze the text
        return render(request, 'analyze.html', params)

    else:
        return HttpResponse("ERROR! you have not selected for removing punctation, Please click it before you analyze")




