from autogen_agentchat.agents import AssistantAgent
from agents.prompts.DataAnalyzerAgentPrompt import DATA_ANALYZER_MSG

def getDataAnalyzerAgent(model_client):

    data_analyzer_agent = AssistantAgent(name='DataAnalyzerAgent',
                                         description="An agent which helps with solving Data analysis task and gives the code as well",
                                         model_client=model_client,
                                         system_message= DATA_ANALYZER_MSG)
    
    return data_analyzer_agent