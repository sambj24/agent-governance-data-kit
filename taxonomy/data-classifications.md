# Data Classifications

| ID | Term | Definition | Guidance |
| --- | --- | --- | --- |
| DC-PUBLIC | Public | Approved for release outside the company. | No agent restriction beyond accuracy review. |
| DC-INTERNAL | Internal | Day to day business data. Harm is low if shared inside. | Vendor agents need contract terms before access. |
| DC-CONFIDENTIAL | Confidential | Business data that would cause real harm if exposed. | Named scopes, logging, no training use by vendor. |
| DC-RESTRICTED | Restricted | Highest sensitivity. Access is named person by named person. | Agents get access only with written approval and short recertification. |
| DC-PHI | PHI | Protected health information under HIPAA. | BAA before any vendor touches it. Minimum necessary rule applies. |
| DC-PII | PII | Personal data that identifies a person. | State purpose and retention. Mask in logs where you can. |
| DC-PCI | PCI | Payment card data in scope of PCI DSS. | Agents should not see raw card data. Use tokens. |
