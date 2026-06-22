pipeline {
    // 1. Run on any available Jenkins executor
    agent any

    // 2. Securely grab DockerHub credentials
    environment {
        DOCKERHUB_CREDENTIALS = credentials('dockerhub-creds')
    }

    stages {

        // 3. Clone latest code from GitHub
        stage('Clone Repository') {
            steps {
                git branch: 'main', url: 'https://github.com/joshisk-git/blog-app.git'
            }
        }

        // 4. Build Docker image from Dockerfile
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t joshisk/blog-app:latest .'
            }
        }

        // 5. Login to DockerHub and push image
        stage('Push to DockerHub') {
            steps {
                sh 'echo $DOCKERHUB_CREDENTIALS_PSW | docker login -u $DOCKERHUB_CREDENTIALS_USR --password-stdin'
                sh 'docker push joshisk/blog-app:latest'
            }
        }

        // 6. Quick container test to make sure image runs without crashing
        stage('Run Container Test') {
            steps {
                sh 'docker rm -f blog-test || true'
                sh 'docker run -d --network host --name blog-test -e DB_HOST=localhost -e DB_NAME=blogdb -e DB_USER=bloguser -e DB_PASSWORD=yourpassword -e DJANGO_SECRET_KEY=django-insecure-test joshisk/blog-app:latest'
                sh 'sleep 5'
                sh 'docker logs blog-test'
                sh 'docker rm -f blog-test'
            }
        }

        // 7. Deploy all manifests to Kubernetes cluster
        stage('Deploy to Kubernetes') {
            steps {
                sh 'kubectl apply -f k8s/namespace.yaml'
                sh 'kubectl apply -f k8s/secret.yaml'
                sh 'kubectl apply -f k8s/postgres-pvc.yaml'
                sh 'kubectl apply -f k8s/postgres-deployment.yaml'
                sh 'kubectl apply -f k8s/postgres-service.yaml'
                sh 'kubectl apply -f k8s/blog-deployment.yaml'
                sh 'kubectl apply -f k8s/blog-service.yaml'
                sh 'kubectl apply -f k8s/ingress.yaml'
            }
        }

    }
}
