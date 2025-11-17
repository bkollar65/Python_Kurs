import openai

def ai_prompt():

    # Prompt vom Benutzer entgegennehmen
    user_prompt = input("Bitte geben Sie Ihren Prompt ein: ")
    
    # OpenAI API Key setzen (sollte als Umgebungsvariable gesetzt werden)
    # openai.api_key = "your-api-key-here"
    
    try:
        # KI abfragen
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": user_prompt}
            ]
        )
        
        # Resultat extrahieren und ausgeben
        result = response.choices[0].message.content
        print("\nAntwort der KI:")
        print(result)
        
    except Exception as e:
        print(f"Fehler bei der API-Anfrage: {e}")

if __name__ == "__main__":
    ai_prompt()