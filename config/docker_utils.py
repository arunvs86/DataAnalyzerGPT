from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
from config.constants import DOCKER_WORK_DIR,DOCKER_TIMEOUT

def getDockerCLE():
    docker = DockerCommandLineCodeExecutor(
        work_dir=DOCKER_WORK_DIR,
        timeout=DOCKER_TIMEOUT
    )

    return docker

async def startDockerContaier(docker):
    print("Starting docker container")
    await docker.start()
    print("Docker container started")

async def stopDockerContaier(docker):
    print("Stopping docker container")
    await docker.stop()
    print("Docker container stopped")