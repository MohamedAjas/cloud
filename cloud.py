


sudo apt-get update
sudo apt-get upgrade
sudo apt-get install apache2
cd  /var/www/html/ 
ls
sudo mv index.html demo.html
sudo touch index.html
sudo nano index.html
after that past here html code and
ctrl + x then type Y and then Enter
sudo touch about.html
after that past here html code and
ctrl + x then type Y and then Enter






First a fall create virtual machine

sudo apt-get update
sudo apt-get upgrade

sudo apt install docker.io

sudo docker --version
docker
sudo systemctl status docker

Run the below command to check the Docker Client and Docker Server information. 
 sudo docker version 

To find all the command in a particular keyword, use the below command. 
	docker image --help (In here we are getting help of image command) 

 We have tried 3 docker checking commands 
• docker –version (check docker installation) 
• sudo docker version (check Docker Client and Docker Server information) 
• sudo docker info (Check the full system information)

Check the disk usage for different components. 
	sudo docker system df

To remove all unused objects. 
	sudo docker system prune 

To check the real time resource usage of different containers. 
	sudo docker stats (To exit type Ctrl+C) 

Search available images from docker registry. 
	sudo docker search httpd (name of the image that you are searching)

To check the existing images. 
	sudo docker images 

To get the httpd image from docker registry to local machine. 
	sudo docker pull httpd (The entire image name) 
HTTPd is a popular web server, and the official HTTPd Doc

To check the running containers and their details. 
	sudo docker ps 

To check all containers and their details. 
	sudo docker ps -a 

To create a container and run the container. – Way 1 
	sudo docker create --name [container_name] [image_name] 
	sudo docker create --name webpage1 httpd 
	sudo docker start [container_name] 
	sudo docker start webpage1 

Then in that terminal stop the running docker by running, 
	sudo docker stop webpage2 

To create a container and run the container. – Way 2 
	sudo docker run --name [container_name] [image_name] 
	sudo docker run --name webpage2 httpd 

Once use the above command (sudo docker run --name webpage2 httpd), 
the container start running. But you cannot use the CLI to continue the 
work. You need to duplicate the session and log again.
 
Then in that terminal stop the running docker by running, 
	sudo docker stop webpage2 

Open another CLI for your Ubuntu machine. Because webpage2 is running on the 
foreground. 
	Solution: -d mentioned that the container is running on background. 
	sudo docker run -d --name webpage3 httpd

Remove the stopped container. 
	Remove a container by its ID: sudo docker rm [container_id] 
	Remove a container by its name: sudo docker rm [container_name]

Remove the running container. Stop the container first and remove. 
	Stop a running container by its ID: sudo docker stop [container_id] 
	Stop a running container by its name: sudo docker stop [container_name] 
	Remove a container by its ID: sudo docker rm [container_id] 
	Remove a container by its name: sudo docker rm [container_name]  

Remove the running container. Force Remove. 
sudo docker rm -f [container_id] 
sudo docker rm -f [container_name]




 ####### PYTHON Image Create Own #########

Now i am going pull python
sudo docker pull python
mkdir python-app
cd python-app
touch app.py
sudo nano app.py
	print("Hello Python")
	name = input("Enter you name: ")
	print(f"Well come to python world, {name}")
then save it

then create a docker file
touch Dockerfile
sudo nano Dockerfile
	FROM python
	WORKDIR /app
	COPY app.py /app/
	CMD ["python","app.py"]
then save it 

sudo docker build -t my-python-app .
sudo docker run -it my-python-app

Login and manage the running container. (-it is for interactive terminal) 
	cd ../
	sudo docker exec -it webpage1 /bin/sh 
	sudo docker exec -it webpage1 /bin/bash 
	ls
	cd /bin
	ls -lrt
	exit





Get docker image’s complete information. 
	sudo docker inspect [image_id] / [image_name] 
Check the history of the commits to a particular image. 
	sudo docker history [image_id] / [image_name] 

How to Save/Backup Docker Images. 
You can save it as .tar format only. 
	sudo docker save [image_id / image_name] >ajas.tar 
Use the ls command and check your backup file. 

sudo docker load -i ajas.tar
sudo docker login
Before pushing the image, I can rename the image with my username. 
	sudo docker tag imagename dockerhubusername/name:v1
	sudo docker tag httpd mohamedajas4747/ajas:v1
	sudo docker push mohamedajas4747/ajas:v1



	  


sudo apt-get update
sudo apt-get upgrade
sudo DEBIAN_FRONTEND=noninteractive apt-get -y install xfce4
sudo DEBIAN_FRONTEND=noninteractive apt-get -y install xfce4 xfce4-goodies
sudo apt install xfce4-session
sudo apt-get -y install xrdp
sudo systemctl enable xrdp
sudo adduser xrdp ssl-cert 
echo xfce4-session >~/.xsession 
sudo systemctl restart xrdp

Add inbound port RDP manually





sudo docker pull httpd
sudo docker create --name webpage1 httpd
sudo docker run httpd
sudo touch main.java
sudo nano main.java
sudo touch Dockerfile
sudo nano Dockerfile
	FROM openjdk:17
	WORKDIR /app
	COPY AJ.java /app
	RUN javac AJ.java
	CMD ["java","AJ"]
sudo docker build -t myjavaapp .
sudo docker run -it myjavaapp
sudo docker -it webpage1 /bin/bash 
sudo docker login
sudo docker tag myjavaapp mohamedajas4747/ajas:v1
sudo docker push mohamedajas4747/ajas:v1
