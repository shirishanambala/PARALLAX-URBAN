import { Card, DevPlaceholder, PageHeader } from '../components/ui'

export function Scenario() {
  return (
    <>
      <PageHeader title="Scenario Analysis" subtitle="Counterfactual what-if simulation for the study area" />
      <Card>
        <DevPlaceholder
          title="Counterfactual scenarios are in development"
          message="No scenario engine exists yet, so this page shows no results. Nothing here is simulated or estimated."
          needs={[
            'A flood-extent or flow model for the study area',
            'Traffic and parking data that can be validated',
            'A scenario definition format (rainfall, event, closure)',
          ]}
        />
      </Card>
    </>
  )
}

export function Risk() {
  return (
    <>
      <PageHeader title="Risk & Decision Support" subtitle="Risk scoring and intervention guidance" />
      <Card>
        <DevPlaceholder
          title="Risk scoring is in development"
          message="No risk model has been built, so no scores are shown. Rainfall, flood, traffic and parking inputs are available as separate monitoring pages."
          needs={[
            'A validated exposure and vulnerability dataset',
            'Georeferenced flood extent',
            'Agreed decision criteria with stakeholders',
          ]}
        />
      </Card>
    </>
  )
}
