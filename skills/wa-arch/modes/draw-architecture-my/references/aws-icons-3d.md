# 3D / isometric AWS icons (`mxgraph.aws3d`)
Old pre-2019 set, few services. Name not in the table = no icon; never guess. Names are case-sensitive (`dynamoDb`).
Style = prefix + extra. Sizes in px; keep the ratio.
```
verticalLabelPosition=bottom;html=1;verticalAlign=top;strokeWidth=1;align=center;outlineConnect=0;dashed=0;shape=mxgraph.aws3d.<name>;
```
D = `fillColor=#ECECEC;strokeColor=#5E5E5E;strokeColor2=#292929;aspect=fixed;`
G = `strokeColor=none;fillColor=#777777;aspect=fixed;`

| name | Display Name | Extra style properties | Size (w x h) |
|---|---|---|---|
| `client` | Client | G | 60 x 104 |
| `end_user` | User (person) | G | 49 x 100 |
| `mobile_worker` | Mobile Worker | G | 36 x 90 |
| `image` | Image/Video | G | 50 x 86 |
| `lambda` | **Lambda** | `fillColor=#ECECEC;strokeColor=#5E5E5E;strokeColor2=#292929;strokeColor3=#ffffff;aspect=fixed;` | 92 x 109 |
| `dynamoDb` | **DynamoDB** | D | 182 x 210 |
| `rds` | RDS | `fillColor=#ECECEC;strokeColor=#5E5E5E;strokeColor2=#292929;strokeColor3=#ffffff;aspect=fixed;` | 123 x 133 |
| `rdsMaster` | RDS Master | D | 123 x 133 |
| `rdsSlave` | RDS Slave | D | 123 x 133 |
| `simpleDb` | SimpleDB | D | 123 x 133 |
| `simpleDb2` | SimpleDB (alt) | D | 182 x 193 |
| `redshift` | Redshift | D | 150 x 190 |
| `s3` | S3 | D | 232 x 239 |
| `s3Bucket` | S3 Bucket | `fillColor=#4286c5;strokeColor=#57A2D8;strokeColor2=#292929;aspect=fixed;` | 62 x 64 |
| `glacier` | Glacier | D | 181 x 192 |
| `ebs` / `ebs2` | EBS | D | 92 x 60 |
| `snapshot` | Snapshot | `fillColor=#4286c5;strokeColor=#57A2D8;strokeColor2=#292929;aspect=fixed;` | 92 x 60 |
| `ami` | AMI | `fillColor=#E8CA45;strokeColor=#FFF215;strokeColor2=#292929;aspect=fixed;` | 92 x 60 |
| `ami2` | AMI (alt) | `fillColor=#FF9900;strokeColor=#ffffff;strokeColor2=#292929;aspect=fixed;` | 74 x 50 |
| `application_server` | EC2 Instance | D | 123 x 124 |
| `instance` | Spot Instance | D | 123 x 97 |
| `elasticBeanstalk` | Elastic Beanstalk | D | 182 x 140 |
| `elasticLoadBalancing` | Elastic Load Balancing | D | 92 x 88 |
| `elasticMapReduce` | Elastic MapReduce | D | 123 x 133 |
| `elasticache` | ElastiCache | Composite (4 stacked `application_server` cells) — or one `application_server` | 264 x 204 |
| `sqs` | SQS | D | 184 x 213 |
| `email` | Email | `strokeColor=#292929;aspect=fixed;` | 43 x 57 |
| `email_service` | Email Service (SES) | D | 151 x 192 |
| `route53` | Route 53 | D | 117 x 134 |
| `cloudfront` | CloudFront | D | 104 x 170 |
| `internetGateway` | Internet Gateway  | D | 117 x 103 |
| `vpcGateway` | VPC Gateway | D | 117 x 103 |
| `customerGateway` | Customer Gateway | D | 117 x 103 |
| `dataCenter` | Data Center | `strokeColor=#5E5E5E;strokeColor2=#292929;aspect=fixed;` | 123 x 142 |
| `dataServer` | Data Server | `strokeColor=#5E5E5E;strokeColor2=#292929;aspect=fixed;` | 123 x 106 |
| `oracleDataCenter` | Oracle Data Center | `fillColor=#ffffff;strokeColor=#5E5E5E;strokeColor2=#292929;fillColor2=#ff0000;fillColor3=#ffffff;aspect=fixed;` | 123 x 142 |
| `oracleDbServer` | Oracle Database Server | `fillColor=#ffffff;strokeColor=#5E5E5E;strokeColor2=#292929;fillColor2=#ff0000;fillColor3=#ffffff;aspect=fixed;` | 123 x 133 |
| `oracleServer` | Oracle Server | `fillColor=#ECECEC;strokeColor=#5E5E5E;strokeColor2=#292929;fillColor2=#ff0000;fillColor3=#ffffff;aspect=fixed;` | 123 x 142 |
| `searchEngine` | Search Engine (CloudSearch) | D | 180 x 192 |
| `securityTokenService` | Security Token Service (STS) | D | 180 x 192 |
| `secureConnection` | Secure Connection (VPN) | `fillColor=#000000;strokeColor=#ffffff;aspect=fixed;` | 57 x 34 |
| `decider` | SWF Decider | D | 74 x 50 |
| `worker` | SWF Worker | D | 74 x 50 |
| `workflowService` | SWF Workflow Service | D | 182 x 148 |
| `application` | Application | `fillColor=#4286c5;strokeColor=#57A2D8;strokeColor2=#292929;aspect=fixed;` | 62 x 69 |
| `application2` | Application (alt) | `fillColor=#86E83A;strokeColor=#B0F373;strokeColor2=#292929;aspect=fixed;` | 62 x 53 |
| `file` | File / Content | `strokeColor=#292929;aspect=fixed;` (or `strokeColor=#2d6195;fillColor=#ffffff;` for the "Content" variant) | 31 x 71 |

## Edges
`edgeStyle=isometricEdgeStyle;endArrow=block;startArrow=none;html=1;` (+ `elbow=vertical;` to bend on the other axis and avoid an icon).

## Layout
Diagonal staircase with one exact step (e.g. `dx=+400, dy=-200`) so edges stay straight. Align icons by bottom-center, not top-left. No platforms underneath. Rest as in `aws.md`.

## Decorative arrows (only if you can render and check)
| suffix | Meaning | Style | Size |
|---|---|---|---|
| `arrowNE` / `arrowSE` / `arrowSW` / `arrowNW` | Solid directional 3D arrow | `fillColor=#000000;aspect=fixed;` | 46 x 26 |
| `arrowlessNE` | Directional edge without arrowhead | `fillColor=#000000;aspect=fixed;` | 32 x 18 |
| `arrowhead2` | Small arrowhead only | `fillColor=#000000;aspect=fixed;` | 19 x 11 |
| `edge2` | Plain 3D edge segment | `strokeColor=#000000;aspect=fixed;` | 97 x 107 |
| `dashedEdge2` / `dashedEdgeDouble2` / `dashedArrowlessEdge2` | Dashed variants | `strokeColor=#2D6195;aspect=fixed;` | 32 x 18 |
| `flatEdge2` / `flatDoubleEdge2` | Flat ribbon connector | `strokeColor=none;fillColor=#F4B934;aspect=fixed;` | 63x36 / 253x144 |
| `reference2` | Reference marker | `fillColor=#2d6195;strokeColor=none;aspect=fixed;` | 30 x 20 |
| `spot2` | Spot marker | `fillColor=#F4B934;strokeColor=none;aspect=fixed;` | 62 x 36 |

## Missing services
Tell the user; use a close stand-in noted in the legend, or the `aws4` icon for that node, or a labeled generic box.

| Requested (no aws3d icon) | Suggested stand-in | Caveat |
|---|---|---|
| API Gateway | `internetGateway` | Conceptually a stretch — flag it in the diagram |
| ECS / EKS / Fargate / containers | `application_server`, or Allied Telesis `storage/Datacenter_Server_Rack.svg` | Generic box, not container-specific |
| SNS / EventBridge / Step Functions | none good | Prefer falling back to the `aws4` icon for just this node |
| Aurora / Neptune / DocumentDB | `rds` | Generic RDS box, not engine-specific |
| CloudWatch / IAM / KMS / Cognito / WAF | none | Prefer falling back to the `aws4` icon for just this node |
| Generic on-prem server / EC2 host | Allied Telesis `computer_and_terminals/Server_Desktop.svg` or `storage/Datacenter_Server_Rack.svg` | Better visual fit than `aws3d.application_server` for a plain "server" node |
| Network switch / router / VPN / load balancer hardware | Allied Telesis `switch/*` or `security/Router_VPN.svg` | Neither AWS library has real network hardware icons |

Other shapes: grep https://raw.githubusercontent.com/jgraph/drawio/master/src/main/webapp/js/diagramly/sidebar/Sidebar-AWS3D.js
