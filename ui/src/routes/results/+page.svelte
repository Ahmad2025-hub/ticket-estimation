<script lang="ts">
	import { Input } from '$lib/components/ui/input';
	import { Label } from '$lib/components/ui/label';
	import { Button } from '$lib/components/ui/button';
	import { Separator } from '$lib/components/ui/separator';
	import * as Collapsible from '$lib/components/ui/collapsible';
	import { buttonVariants } from '$lib/components/ui/button';
	import * as Chart from '$lib/components/ui/chart';
	import { BarChart } from 'layerchart';

	import type { PageProps } from './$types';
	import { toast } from 'svelte-sonner';
	import { TICKET_ESTIMATION_OPTIONS } from '$lib/model/ticket';

	let { data, form }: PageProps = $props();

	$effect(() => {
		if (form?.error) {
			toast.error(form?.error);
		}
	});

	type ChartData = Record<
		string,
		{
			option: number;
			amount: number;
		}[]
	>;
	let chartData = $derived.by(() => {
		let value: any = {};
		for (const result of data.results) {
			value[result.ticket_id] = Object.keys(TICKET_ESTIMATION_OPTIONS).map((opt) => {
				const option = Number.parseInt(opt);
				return {
					option,
					amount: result.estimates.filter((est) => est.option === option).length
				};
			});
		}
		return value as ChartData;
	});

	const chartConfig = {
		desktop: {
			label: 'Desktop',
			color: '#2563eb'
		},
		mobile: {
			label: 'Mobile',
			color: '#60a5fa'
		}
	} satisfies Chart.ChartConfig;
</script>

<h1 class="scroll-m-20 text-4xl font-extrabold tracking-tight lg:text-5xl">Estimation Results</h1>

<div
	class="mx-auto my-8 flex w-fit flex-col items-center rounded border-1 border-gray-200 bg-gray-100 px-3 py-2 shadow"
>
	<div class="mb-10">
		<Label for="secret" class="mb-2 text-lg font-bold">Provide the password:</Label>
		<form method="POST" action="?/login" class="flex w-full max-w-sm items-center space-x-2">
			<Input
				type="password"
				placeholder="Password"
				id="secret"
				name="secret"
				class="rounded border-1 border-gray-200 bg-gray-100/25 px-2 py-1"
				value={form?.secret}
			/>
			<Button type="submit" variant="submit">Submit</Button>
		</form>
	</div>
</div>

<div
	class="mx-auto my-8 flex w-fit flex-col items-center rounded border-1 border-gray-200 bg-gray-100 px-3 py-2 shadow"
>
	{#each data.results as result}
		<h2 class="mt-10 mb-2 font-mono font-bold first:mt-2">#{result.ticket_id} - #{result.title}</h2>
		<Collapsible.Root>
			<div class="flex items-center justify-between space-x-4">
				<h3>Graph</h3>
				<Collapsible.Trigger
					class={buttonVariants({
						variant: 'ghost',
						size: 'sm',
						class: 'w-9 p-0'
					})}><span class="icon-[solar--chart-2-bold] sr-only">Toggle</span></Collapsible.Trigger
				>
			</div>

			<Collapsible.Content>
				<Chart.Container config={chartConfig} class="min-h-[200px] w-full">
					<BarChart data={chartData[result.ticket_id]} x="option" y="amount">
						{#snippet tooltip()}
							<Chart.Tooltip />
						{/snippet}
					</BarChart>
				</Chart.Container>
			</Collapsible.Content>
		</Collapsible.Root>
		<Separator class="last:hidden" />
	{/each}
</div>
