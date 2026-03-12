import asyncio
from team.analyzer_gpt import get_analyzer_gpt_team
from config.model_client import get_model_client
from config.docker_utils import getDockerCLE,startDockerContaier,stopDockerContaier
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.base import TaskResult


async def main():
    model_client = get_model_client()
    docker = getDockerCLE()

    team = get_analyzer_gpt_team(docker,model_client)

    try:
        task = 'Can you give me a graph of survived and died in my data titanic.csv and save it as output.png'

        await startDockerContaier(docker)

        async for message in team.run_stream(task=task):
            print('='*40)
            if isinstance(message,TextMessage):
                print(message.source, ":", message.content)
                
            elif isinstance(message,TaskResult):
                print("Stop Reason :" , message.stop_reason) 

    except Exception as e:
        print(e)
    finally:
        await stopDockerContaier(docker)


if (__name__=='__main__'):
    asyncio.run(main())