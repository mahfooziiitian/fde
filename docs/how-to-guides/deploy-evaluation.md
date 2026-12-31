# Deploy the private evaluation job

This optional exercise runs the [manufacturing benchmark](../tutorials/build-ai-evaluation-harness.md)
as a manually invoked Lambda function. It has no public endpoint. Use an
authorized AWS sandbox with an existing private, versioned S3 bucket in the
same region. Deployment, logs, alarms and storage may incur charges.

1. Run `make evaluate` and `uvx cfn-lint==1.64.0 infrastructure/evaluation.yaml`.
2. Set BUCKET to the approved bucket name. Package only the standalone
   module. Record the returned version for rollback.

```bash
uv run --locked python -c 'from zipfile import ZipFile; ZipFile("evaluation.zip", "w").write("lab/evaluation.py", "evaluation.py")'
VERSION=$(aws s3api put-object --bucket "$BUCKET" --key fde/evaluation.zip \
  --body evaluation.zip --query VersionId --output text)
```

3. Verify VERSION is a real version ID. Review the stack changes with the
   environment owner. The template grants the function writes to its own
   log group and creates an error alarm. It has no notification subscription.

```bash
aws cloudformation deploy --stack-name fde-evaluation \
  --template-file infrastructure/evaluation.yaml --capabilities CAPABILITY_IAM \
  --parameter-overrides ArtifactBucket="$BUCKET" ArtifactKey=fde/evaluation.zip ArtifactVersion="$VERSION"
FUNCTION=$(aws cloudformation describe-stacks --stack-name fde-evaluation \
  --query 'Stacks[0].Outputs[0].OutputValue' --output text)
aws lambda invoke --function-name "$FUNCTION" report.json
```

4. Confirm the invocation has no FunctionError and report.json contains seven
   passes. Inspect the Lambda Errors alarm and the log group. To roll back,
   redeploy with the prior tested object version and repeat the invocation.
5. After the exercise delete only the dedicated stack with
   `aws cloudformation delete-stack --stack-name fde-evaluation`. Wait for
   deletion and remove only the exercise object versions under the approved
   retention policy. Keep shared buckets intact.
