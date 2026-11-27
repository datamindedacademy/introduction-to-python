import { defineMermaidSetup } from '@slidev/types'

// Dataminded palette for every Mermaid diagram: navy, violet and lavender.
export default defineMermaidSetup(() => ({
  theme: 'base',
  themeVariables: {
    fontFamily: 'DM Sans',
    primaryColor: '#e9edff',
    primaryBorderColor: '#543edc',
    primaryTextColor: '#080635',
    lineColor: '#543edc',
    edgeLabelBackground: '#ffffff',
  },
}))
