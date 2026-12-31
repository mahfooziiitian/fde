# Deploy a private desk rehearsal

Use an authorized AWS sandbox with two private subnets, a VPC, an existing
ECS execution role for image pulls and logging, and a security group assigned
only to approved pilot clients. The subnets need routes or endpoints for ECR,
S3 and CloudWatch Logs. Deployment creates billable resources.

This synthetic Fargate service uses the rules path and public demo identities.
Do not place customer records in it. It has no public IP or external load
balancer. Restrict HTTP access to the designated client group.

1. Run `make ci`. Build the same Linux amd64 image from the root with
   `docker build --platform linux/amd64 -f lab/Dockerfile -t desk:pilot .`.
   Publish through your approved ECR release process and record the immutable
   repository URI with its digest as IMAGE.
2. Set VPC, SUBNETS (comma-separated IDs), CLIENT_GROUP and EXECUTION_ROLE
   to the approved values. Review this change set before execution.

```bash
aws cloudformation deploy --stack-name fde-desk-pilot \
  --template-file infrastructure/desk.yaml --no-execute-changeset \
  --parameter-overrides Vpc="$VPC" PrivateSubnets="$SUBNETS" \
    PilotClientGroup="$CLIENT_GROUP" ExecutionRoleArn="$EXECUTION_ROLE" Image="$IMAGE"
```

3. Execute the reviewed change set in the sandbox. Use the stack outputs
   to locate the service in ECS and read the current task's private address.
   From the designated client, run `make test-e2e E2E_URL=http://PRIVATE_IP:8000`
   with that address substituted. Repeat after a task replacement.
4. Review the task log group for request IDs and elapsed time. ECS monitors
   readiness and can roll back a failed update to a completed deployment.
   For a functional regression redeploy the last verified digest and replay
   both regional checks. A first deployment has no prior version.
5. Remove the dedicated stack after the exercise with
   `aws cloudformation delete-stack --stack-name fde-desk-pilot`.
   Verify deletion. Retain shared networking, roles and registry resources
   according to the sandbox owner's policy.
