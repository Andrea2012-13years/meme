meme_dict = {
            "CRINGE": "Qualcosa di eccezionalmente strano o imbarazzante",
            "LOL": "Una risposta comune a qualcosa di divertente",
            "BRO": "per indicare un amico",
            "BOOMER": "per indicare una persona vecchia",
            "CHILL": "calma",
            "CRUSH": "per indicare la persona di cui hai una cotta",
            "CRINGE": "per indicare qualcosa di imbarazzante",
}
for i in range(5):
    print(meme_dict.keys())
    parola = input("Scrivi una parola che non capisci (usa solo lettere maiuscole!): ")
    
    if parola in meme_dict.keys():
        valore = meme_dict[parola]
        print(valore)
        print(".....")
        print(".....")
        print(".....")
    else:
        print("ricontrolla, parola non trovata")
