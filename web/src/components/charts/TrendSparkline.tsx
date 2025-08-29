import React, { useEffect, useRef } from 'react'
import * as d3 from 'd3'
type Point = { date: string, value: number }
export default function TrendSparkline({ data }: { data: Point[] }){
  const ref = useRef<SVGSVGElement|null>(null)
  useEffect(()=>{
    if(!ref.current) return
    const svg = d3.select(ref.current)
    const width = 600, height = 200, margin = {top:10,right:10,bottom:20,left:30}
    svg.selectAll('*').remove()
    svg.attr('width', width).attr('height', height)
    const x = d3.scaleUtc().domain(d3.extent(data, d=> new Date(d.date)) as [Date,Date]).range([margin.left, width - margin.right])
    const y = d3.scaleLinear().domain([0, d3.max(data, d=> d.value) || 100]).range([height - margin.bottom, margin.top])
    const line = d3.line<Point>().x(d=>x(new Date(d.date))).y(d=>y(d.value))
    svg.append('g').attr('transform', `translate(0,${height-margin.bottom})`).call(d3.axisBottom(x).ticks(6))
    svg.append('g').attr('transform', `translate(${margin.left},0)`).call(d3.axisLeft(y).ticks(5))
    svg.append('path').datum(data).attr('fill','none').attr('stroke','currentColor').attr('stroke-width',2).attr('d', line as any)
  },[data])
  return <svg ref={ref}></svg>
}
