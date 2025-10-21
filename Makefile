include .env

build:
	sam build

deployd:
	@sam build && sam deploy --config-env develop

deployp:
	@sam build && sam deploy --config-env production

deploys:
	@sam build && sam deploy --config-env staging

puteventd:
	aws events put-events --entries file://event.json --profile savviedev

puteventp:
	aws events put-events --entries file://event.json --profile savvieprod

putevents:
	aws events put-events --entries file://event.json --profile savviestage	

val:
	sam validate --lint

logs:
	sam logs --stack-name $(STACK_NAME) --tail --profile $(AWS_PROFILE)

pushdockerd:
	aws ecr get-login-password --region us-east-1 --profile savviedev | docker login --username AWS --password-stdin 983546928109.dkr.ecr.us-east-1.amazonaws.com && \
  docker build -t etl-batch-dy-daily . && \
  docker tag etl-batch-dy-daily:latest 983546928109.dkr.ecr.us-east-1.amazonaws.com/etl-batch-dy-daily:latest && \
  docker push 983546928109.dkr.ecr.us-east-1.amazonaws.com/etl-batch-dy-daily:latest

pushdockerp:
	aws ecr get-login-password --region us-east-1 --profile savvieprod | docker login --username AWS --password-stdin 462644898121.dkr.ecr.us-east-1.amazonaws.com && \
	docker build -t etl-batch-dy-daily . && \
	docker tag etl-batch-dy-daily:latest 462644898121.dkr.ecr.us-east-1.amazonaws.com/etl-batch-dy-daily:latest && \
	docker push 462644898121.dkr.ecr.us-east-1.amazonaws.com/etl-batch-dy-daily:latest

pushdockers:
	aws ecr get-login-password --region us-east-1 --profile savviestage | docker login --username AWS --password-stdin 207993557061.dkr.ecr.us-east-1.amazonaws.com && \
	docker build -t etl-batch-dy-daily . && \
	docker tag etl-batch-dy-daily:latest 207993557061.dkr.ecr.us-east-1.amazonaws.com/etl-batch-dy-daily:latest && \
	docker push 207993557061.dkr.ecr.us-east-1.amazonaws.com/etl-batch-dy-daily:latest