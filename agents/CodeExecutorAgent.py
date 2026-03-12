## this agent is to execute python code inside a docker image

from autogen_agentchat.agents import CodeExecutorAgent
from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
from autogen_agentchat.messages import TextMessage
from autogen_core  import CancellationToken
import asyncio

def getCodeExecutorAgent(code_executor):

    code_executor_agent = CodeExecutorAgent(name='CodeExecutor',code_executor=code_executor)

    return code_executor_agent
