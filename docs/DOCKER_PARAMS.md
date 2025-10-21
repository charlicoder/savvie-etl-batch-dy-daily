# Instructions on Parameters for Docker

## Can I pass parameters to my JobDefinition?

Certainly, you can pass parameters to your AWS Batch JobDefinition. The AWS Batch API provides a `parameters` property within the `JobDefinition` resource that allows you to specify default parameters or parameter substitution placeholders. [1]

In your YAML template, you can define the `parameters` property under the `AWS::Batch::JobDefinition` resource. For example:

```yaml
Resources:
  MyJobDefinition:
    Type: AWS::Batch::JobDefinition
    Properties:
      JobDefinitionName: my-job-definition
      Type: container
      ContainerProperties:
        Image: my-job-container-image
        Command: 
          - python
          - my-job-script.py
          - --input-file
          - !Ref InputFile
        Environment:
          - Name: PARAM1
            Value: !Ref Param1
          - Name: PARAM2 
            Value: !Ref Param2
      Parameters:
        InputFile: /path/to/input/file.txt
        Param1: default-value-1
        Param2: default-value-2
```

In this example, the `JobDefinition` has two parameters defined: `InputFile`, `Param1`, and `Param2`.These parameters can then be referenced in other parts of the template, such as the `Command` and `Environment` properties of the `ContainerProperties`.

When you submit a job using this job definition, you can override the default parameter values by specifying new values in the `JobDefinition` property of the `SubmitJob` API call.

```python
response = batch_client.submit_job(
    jobName='my-job-name',
    jobDefinition='my-job-definition',
    parameters={
        'InputFile': '/path/to/different/file.txt',
        'Param1': 'custom-value-1',
        'Param2': 'custom-value-2'
    }
)
```

This allows you to reuse the same job definition with different input parameters for each job submission.
  
[1] JobDefinition - AWS Batch  
[docs.aws.amazon.com > batch > latest > ... > API_JobDefinition.html](https://docs.aws.amazon.com/batch/latest/APIReference/API_RegisterJobDefinition.html)

## For passing parameters to the app in docker, is it better to use ContainerProperties > Environment

Yes, using the `Environment` property within the `ContainerProperties` of the AWS Batch `JobDefinition` is generally the recommended approach for passing parameters to the application running in the Docker container. [1]

There are a few reasons why using the `Environment` property is preferred over other options:

1. **Flexibility**: The `Environment` property allows you to pass any arbitrary key-value pairs as environment variables to the container. This provides a flexible and extensible way to configure your application without having to modify the container image or the job definition itself.

2. **Separation of Concerns**: By keeping the parameters separate from the container image and job definition, you can more easily reuse the same job definition with different parameter values. This promotes a cleaner separation of concerns between the infrastructure and the application-specific configuration.

3. **Security**: Environment variables are a more secure way of passing sensitive information, such as API keys or database credentials, to the container compared to embedding them directly in the job definition or the container image.

4. **Portability**: Environment variables are a standard way of configuring applications in a containerized environment, making your job definition more portable and easier to integrate with other systems or platforms.

In contrast, other options like using the `Command` property to pass parameters directly to the container entrypoint or using the `ContainerProperties > Arguments` property are less flexible and can make the job definition more tightly coupled to the specific application implementation.

Therefore, using the `Environment` property within the `ContainerProperties` of the AWS Batch `JobDefinition` is generally the recommended and most effective way to pass parameters to the application running in the Docker container. [2]

Sources

[1] ContainerOverrides - AWS Batch  
[docs.aws.amazon.com > batch > latest > ... > API_ContainerOverrides.html](https://docs.aws.amazon.com/batch/latest/APIReference/API_ContainerOverrides.html)

[2] ContainerProperties - AWS Batch  
[docs.aws.amazon.com > batch > latest > ... > API_ContainerProperties.html](https://docs.aws.amazon.com/batch/latest/APIReference/API_ContainerProperties.html)

## Can I pass params from the EventBus into the docker container?

Yes, you can pass parameters from the Amazon EventBridge event to the Docker container running in your AWS Batch job. This can be achieved by leveraging the `BatchParameters` feature in Amazon EventBridge. [1]

When you configure an AWS Batch job as the target for an Amazon EventBridge rule, you can specify the `BatchParameters` in the target configuration. These parameters will then be passed to the AWS Batch job when the event is triggered.

Here's an example of how you can pass parameters from the EventBridge event to the Docker container:

1. In your AWS Batch job definition, define the parameters you want to accept in the `Parameters` section of the `JobDefinition`:

```yaml
Resources:
  MyJobDefinition:
    Type: AWS::Batch::JobDefinition
    Properties:
      JobDefinitionName: my-job-definition
      Type: container
      ContainerProperties:
        Image: my-job-container-image
        Command:
          - python
          - my-job-script.py
          - --input-file
          - !Ref InputFile
          - --param1
          - !Ref Param1
          - --param2
          - !Ref Param2
        Environment:
          - Name: INPUT_FILE
            Value: !Ref InputFile
          - Name: PARAM1
            Value: !Ref Param1
          - Name: PARAM2
            Value: !Ref Param2
      Parameters:
        InputFile: /path/to/input/file.txt
        Param1: default-value-1
        Param2: default-value-2
```

1. In your Amazon EventBridge rule, configure the AWS Batch job as the target and specify the  `BatchParameters` to be passed to the job:

```json
{
    "Source": "com.example.my-service",
    "Detail-type": "my-event",
    "Detail": {
        "inputFile": "s3://my-bucket/my-file.txt",
        "param1": "custom-value-1",
        "param2": "custom-value-2"
    },
    "Targets": [
        {
            "Arn": "arn:aws:batch:us-west-2:123456789012:job-definition/my-job-definition:1",
            "Id": "my-batch-job-target",
            "RoleArn": "arn:aws:iam::123456789012:role/my-eventbridge-role",
            "BatchParameters": {
                "JobDefinition": "my-job-definition",
                "JobName": "my-batch-job",
                "Parameters": {
                    "InputFile": "$.Detail.inputFile",
                    "Param1": "$.Detail.param1",
                    "Param2": "$.Detail.param2"
                }
            }
        }
    ]
}
```

In this example, the `BatchParameters` section maps the event details to the parameters defined in the job definition. When the event is triggered, the specified parameters will be passed to the Docker container running the AWS Batch job.

Inside the container, you can then access these parameters using the environment variables defined in the job definition (`INPUT_FILE`, `PARAM1`, `PARAM2`).

This approach allows you to decouple the event-driven logic from the job definition, making it more flexible and reusable across different event sources or job requirements.

Sources
[1] BatchParameters - Amazon EventBridge
[docs.aws.amazon.com > eventbridge > latest > ... > API_BatchParameters.html](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_BatchParameters.html)
