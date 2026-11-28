# Python To-Do List: Docker Assignment

A tiny beginner-friendly web app for adding, completing, and deleting tasks. It uses Python and Flask, then Docker packages it into an image.

## Project files

- `app.py` — the Flask application and its page.
- `requirements.txt` — Python packages needed by the app.
- `Dockerfile` — instructions Docker uses to create the image.

## Requirements

Install Docker Desktop for your operating system and start it. The Docker engine must be running before `docker build` or `docker run` can work. Check with:

```bash
docker --version
docker info
```

## Build the image

Open a terminal in this project folder (the folder containing `Dockerfile`) and run:

```bash
docker build -t python-todo:1.0 .
```

The final `.` means “use the current folder as the build context.” The `-t` option gives the image a convenient name.

## Run the container

```bash
docker run --rm -p 5000:5000 --name python-todo-app python-todo:1.0
```

Open <http://localhost:5000> in a browser. Keep the terminal open while using the app. Press `Ctrl+C` to stop it. Because this beginner version stores tasks in memory, tasks disappear when the container stops.

To run it in the background instead:

```bash
docker run -d --rm -p 5000:5000 --name python-todo-app python-todo:1.0
```

Then stop it with:

```bash
docker stop python-todo-app
```

## Optional: publish to Docker Hub

1. Create a repository on Docker Hub, for example `python-todo`.
2. Sign in from the terminal: `docker login`.
3. Replace `YOUR_DOCKERHUB_USERNAME` below with your Docker Hub username:

```bash
docker tag python-todo:1.0 YOUR_DOCKERHUB_USERNAME/python-todo:1.0
docker push YOUR_DOCKERHUB_USERNAME/python-todo:1.0
```

Anyone with access to the image can then run it using that full image name.

## How the Dockerfile works

- `FROM` selects a small Python base image.
- `WORKDIR` sets the working folder inside the image.
- `COPY` adds the dependency list and app source code.
- `RUN` installs Flask while building the image.
- `EXPOSE` documents the app's container port.
- `CMD` starts the app when a container runs.

The app listens on `0.0.0.0:5000` inside the container. The `-p 5000:5000` option connects that port to port 5000 on your computer.
