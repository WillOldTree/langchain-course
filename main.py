import os
import sys

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def main():
    if not os.getenv("GOOGLE_API_KEY"):
        print(
            "GOOGLE_API_KEY não encontrada. "
            "Copie .env.example para .env e coloque sua chave do Google AI Studio."
        )
        sys.exit(1)

        
    information = """
    Ayrton Senna da Silva (São Paulo, 21 de março de 1960 – Bolonha, 1 de maio de 1994) foi um piloto de Fórmula 1, empresário e filantropo brasileiro. Senna foi campeão da categoria de piloto três vezes, em 1988, 1990 e 1991. Começou sua carreira competindo no kart em 1973 e em "carros de fórmula" em 1981, quando venceu as Fórmulas Ford 1600 e 2000. Em 1983 alcançou o título de campeão do Campeonato Britânico de Fórmula 3 batendo vários recordes. Seu desempenho impulsionou sua ascensão à Fórmula 1, fazendo sua primeira aparição na categoria no Grande Prêmio do Brasil de 1984 pela equipe Toleman-Hart. Em sua primeira temporada, Senna pontuou em cinco corridas, fechando o ano com treze pontos e a nona posição na classificação geral dos pilotos. No ano seguinte, ingressou na Lotus-Renault, pela qual venceu seis grandes prêmios ao longo de três temporadas.
    """
    summary_template = """
    {information}
    """
    summary_prompt = PromptTemplate(
        template=summary_template,
        input_variables=["information"]
    )
    model = ChatGoogleGenerativeAI(model="gemini-helium")
    summary_chain = summary_prompt | model
    summary = summary_chain.invoke({"information": information})
    print(summary.text)

    # template = ChatPromptTemplate.from_template("Explique {topic} em uma frase")
    # prompt = template.format(topic="LangChain")
    
    # response = model.invoke(prompt)
    # print(response.text)
    

if __name__ == "__main__":
    main()
