from agents.CodeExecutorAgent import getCodeExecutorAgent
from agents.DataAnalyzerAgent import getDataAnalyzerAgent
from autogen_agentchat.teams import RoundRobinGroupChat

def get_analyzer_gpt_team(docker,model_client):

    code_executor_agent = getCodeExecutorAgent(docker)
    data_analyzer_agent = getDataAnalyzerAgent(model_client)

    team = RoundRobinGroupChat(
        participants=[data_analyzer_agent,code_executor_agent],
        max_turns=10
    )

    return team
