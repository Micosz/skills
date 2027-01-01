# AWS diagram

## Layout
- Flow left to right: users/UI left, data/external right. Parallel paths = horizontal lanes. Secondary (monitoring, DLQ) below, 280px+ gap.
- Gaps: 220px+ between icons, 250px+ between lanes, same step everywhere.
- Canvas `pageWidth="2400" pageHeight="1400"`, viewport `dx="2800" dy="1600"`; fit to content, balanced.
- First cell after root = background (stops black PNG export), then title block. Legend if needed.
```xml
<mxCell value="" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#F5F5F5;strokeColor=none;" vertex="1" parent="1">
  <mxGeometry x="0" y="0" width="2400" height="1400" as="geometry" />
</mxCell>
```
```xml
<mxCell value="&lt;b&gt;Diagram Title&lt;/b&gt;&lt;br&gt;Author | Date | Version" style="text;html=1;align=left;verticalAlign=top;whiteSpace=wrap;rounded=0;fontSize=14;spacing=8;" vertex="1" parent="1">
  <mxGeometry x="40" y="30" width="420" height="60" as="geometry" />
</mxCell>
```
- Straight edges: nodes share an axis; a branch shares its parent's center (`child.x = parent.center_x - child.width/2`). Max 1 bend, ideally 0; more = move the node.
- No edge through an unrelated icon or on top of another edge; offset parallel edges; few crossings. Trace every edge at the end.

## Icons
Library `mxgraph.aws4`. Main 78x78, secondary 65x65, label 12px, `sketch=0`. Groups always `fillColor=none`.
- Service (`resourceIcon`): `strokeColor=#ffffff`. Resource (standalone shape): `strokeColor=none`. Mixing these up breaks icons.
- 3D/isometric asked: `aws-icons-3d.md` (+ `aws-icons-allied-telesis.md` for generic hardware), never flat icons on fake platforms.

| Service | resIcon | fillColor |
|---------|---------|-----------|
| Lambda | `mxgraph.aws4.lambda` | `#ED7100` |
| API Gateway | `mxgraph.aws4.api_gateway` | `#E7157B` |
| EventBridge | `mxgraph.aws4.eventbridge` | `#E7157B` |
| SNS | `mxgraph.aws4.sns` | `#E7157B` |
| SES | `mxgraph.aws4.simple_email_service` | `#DD344C` |
| Step Functions | `mxgraph.aws4.step_functions` | `#E7157B` |
| DynamoDB | `mxgraph.aws4.dynamodb` | `#C925D1` |
| RDS | `mxgraph.aws4.rds` | `#C925D1` |
| S3 | `mxgraph.aws4.s3` | `#7AA116` |
| CloudFront | `mxgraph.aws4.cloudfront` | `#8C4FFF` |
| Route 53 | `mxgraph.aws4.route_53` | `#8C4FFF` |
| ECS | `mxgraph.aws4.ecs` | `#ED7100` |
| EC2 | `mxgraph.aws4.ec2` | `#ED7100` |

Style:
```
sketch=0;points=[[0,0,0],[0.25,0,0],[0.5,0,0],[0.75,0,0],[1,0,0],[0,1,0],[0.25,1,0],[0.5,1,0],[0.75,1,0],[1,1,0],[0,0.25,0],[0,0.5,0],[0,0.75,0],[1,0.25,0],[1,0.5,0],[1,0.75,0]];outlineConnect=0;fontColor=#232F3E;fillColor=<COLOR>;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=12;fontStyle=0;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.<SERVICE>
```
SQS = productIcon, 70x100:
```
sketch=0;outlineConnect=0;fontColor=#232F3E;gradientColor=none;strokeColor=#ffffff;fillColor=#232F3E;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;shape=mxgraph.aws4.productIcon;prIcon=mxgraph.aws4.sqs
```

| Shape | shape value | fillColor |
|-------|-------------|-----------|
| Client/Browser | `mxgraph.aws4.client` | `#232F3D` |
| Traditional Server | `mxgraph.aws4.traditional_server` | `#232F3D` |
| Firewall | `mxgraph.aws4.generic_firewall` | `#232F3D` |
| ALB | `mxgraph.aws4.application_load_balancer` | `#8C4FFF` |
| NLB | `mxgraph.aws4.network_load_balancer` | `#8C4FFF` |
| VPC Endpoint | `mxgraph.aws4.endpoints` | `#8C4FFF` |

| Group | grIcon | strokeColor |
|-------|--------|-------------|
| AWS Cloud | `mxgraph.aws4.group_aws_cloud_alt` | `#232F3E` |
| Account | `mxgraph.aws4.group_account` | `#CD2264` |
| On-premise | `mxgraph.aws4.group_on_premise` | `#5A6C86` |
| Corporate DC | `mxgraph.aws4.group_corporate_data_center` | `#388E3C` |
| VPC | `mxgraph.aws4.group_vpc2` | `#8C4FFF` |
| Subnet (public) | `mxgraph.aws4.group_security_group` | `#7AA116` |
| Subnet (private) | `mxgraph.aws4.group_security_group` | `#147EBA` |

Groups: style needs `container=1;dropTarget=1;`; children `parent="<group-id>"` with coordinates relative to it; edges across groups `parent="1"`.

**Names**: only from these files, never guess. Blank box = wrong name.
- Broken: `dynamodb_table`, `dynamodb_stream` (use `dynamodb` + label), `general_saml_token`, `endpoint`, `kinesis_data_streams`
- Legacy: OpenSearch `elasticsearch_service`; MSK `managed_streaming_for_kafka`; IAM Identity Center `single_sign_on`; VPC Peering `shape=mxgraph.aws4.peering;strokeColor=none`
- Not listed: check `Sidebar-AWS4.js` in draw.io source, else this generic icon + label, never a plain rectangle:
```
sketch=0;outlineConnect=0;fontColor=#232F3E;fillColor=#232F3E;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=12;fontStyle=0;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.general_AWScloud
```

## Edges
```
edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2;exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;
```
- Always `source` + `target` ids and exit/entry points. To above/below: `exitX=0.5;exitY=1;exitDx=0;exitDy=0;` / `entryX=0.5;entryY=0;entryDx=0;entryDy=0;`
- Labels 1-2 words, only if not obvious: `labelBackgroundColor=#F5F5F5;fontSize=11;`. No label: omit `value`.
- Solid = main; `dashed=1` = async/optional; `dashed=1;strokeColor=#DD344C` = error.

## Audience
Unclear: ask technical or not. Technical: service names, protocols, CIDR, sizes. Non-technical: action labels, numbered edges `value="①"` (second flow ❶) with `fontSize=14;fontStyle=1;labelBackgroundColor=#ffffff;`.
Complex: several `<diagram>` pages, overview first, then details.

## Check
XML: no comments, escaped characters, unique ids, every edge has ends + `<mxGeometry relative="1" as="geometry" />`, icon names and stroke colors right, groups and parents right.
Then export, look for blank icons, overlaps, crooked labels; fix, re-export.
CLI: macOS `/Applications/draw.io.app/Contents/MacOS/draw.io`, Linux `drawio`, Windows `"C:\Program Files\draw.io\draw.io.exe"`
`<CLI> -x -f <png|svg|pdf> -e -b 10 -o name.drawio.png name.drawio` (`-e` keeps it editable)

Style reference: https://raw.githubusercontent.com/jgraph/drawio-mcp/main/shared/style-reference.md
