# /analyze-market Command

Conduct comprehensive market analysis with PEST, SWOT, and 3C frameworks for IR draft preparation.

## Usage
```
/analyze-market [company_code] [company_name] [industry]
```

## What This Command Does

1. **Reads existing company information** from the company's folder
2. **Conducts web research** to gather market data
3. **Performs three analyses**:
   - PEST (Political, Economic, Social, Technological)
   - SWOT (Strengths, Weaknesses, Opportunities, Threats)
   - 3C (Customer, Company, Competitor)
4. **Creates formatted report** with verified sources
5. **Saves to ir_draft folder** with proper timestamp

## Process Flow

1. **Information Gathering**
   - Check `from_clients` folder for emails and requirements
   - Read existing company data from `data/text` folders
   - Review previously disclosed PDFs

2. **Market Research**
   - Search for market size and growth data
   - Identify key competitors (minimum 3-5)
   - Gather industry trends and forecasts
   - Verify all sources and URLs

3. **Strategic Analysis**
   - Apply PEST framework to external environment
   - Conduct SWOT analysis for strategic positioning
   - Perform 3C analysis for competitive landscape

4. **Report Generation**
   - Create comprehensive markdown report
   - Include all sources with verified URLs
   - Format according to IR disclosure standards
   - Save with timestamp: `YYYY-MM-DD_[CompanyName]_市場調査レポート.md`

## Required Inputs

- **Company code**: Stock code (e.g., 5216)
- **Company name**: Full company name in Japanese
- **Industry**: Primary industry sector

## Output Location

Reports are saved to:
```
web_search_listed_companies/[code]_[company]/from_clients/[date]_[project]/ir_draft/
```

## Quality Standards

- All data must include sources with URLs
- Use recent data (within 2 years when possible)
- Cross-verify information from multiple sources
- Focus on actionable insights for IR drafts
- Maintain professional Japanese business language

## Example Output Structure

```markdown
# [Company] 市場調査レポート

## 1. 市場概要
- Current market size and forecast
- Growth drivers
- Industry structure

## 2. PEST分析
- Political: Regulations, policies
- Economic: Market dynamics, growth
- Social: Demographic trends
- Technological: Innovation landscape

## 3. SWOT分析
- Strengths: Competitive advantages
- Weaknesses: Areas for improvement
- Opportunities: Growth potential
- Threats: Risk factors

## 4. 3C分析
- Customer: Needs and segments
- Company: Resources and capabilities
- Competitor: Market positioning

## 5. 戦略的提言
- Recommendations based on analysis
- Risk mitigation strategies

## 参考資料
- All sources with verified URLs
```

## Integration with IR Drafts

This analysis directly supports:
- 市場環境 section of IR disclosure
- 事業戦略 formulation
- リスクと対応策 identification
- 競争優位性 articulation

## Best Practices

1. Start analysis immediately after reading client requirements
2. Use multiple search queries to gather comprehensive data
3. Prioritize official sources (government, industry associations)
4. Always verify URL accessibility
5. Connect analysis findings to business implications