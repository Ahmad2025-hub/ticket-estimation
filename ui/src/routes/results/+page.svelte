<script lang="ts">
	import { Input } from '$lib/components/ui/input';
	import { Label } from '$lib/components/ui/label';
	import { Button } from '$lib/components/ui/button';
	import * as Collapsible from '$lib/components/ui/collapsible';
	import { buttonVariants } from '$lib/components/ui/button';
	import * as Chart from '$lib/components/ui/chart/index';
	import { BarChart, Tooltip } from 'layerchart';

	import type { PageProps } from './$types';
	import { toast } from 'svelte-sonner';
	import { TICKET_ESTIMATION_OPTIONS } from '$lib/model/ticket';
	import { slide } from 'svelte/transition';

	let { data, form }: PageProps = $props();

	$effect(() => {
		if (form?.error) {
			toast.error(form?.error);
		}
	});

	let collapsible = $state(
		Object.fromEntries(data?.results.map((r) => [r.ticket_id, false]) ?? [])
	);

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
					key: 'option',
					option,
					amount: result.estimates.filter((est) => est.option === option).length
				};
			});
		}
		return value as ChartData;
	});

	const chartConfig = {
		option: {
			label: 'Votes',
			color: '#2563eb'
		}
	} satisfies Chart.ChartConfig;

	function toggleCollapsibles() {
		if (Object.values(collapsible).some((b) => !b)) {
			for (const key in collapsible) {
				collapsible[key] = true;
			}
		} else {
			for (const key in collapsible) {
				collapsible[key] = false;
			}
		}
	}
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

{#if data.results.length > 0}
	<div
		class="mx-auto my-8 flex w-fit flex-col items-center rounded border-1 border-gray-200 bg-gray-100 px-3 py-2 shadow"
	>
		<Button
			class="ml-auto bg-gray-100/80 hover:bg-gray-200"
			variant="outline"
			onclick={toggleCollapsibles}>Toggle all</Button
		>
		{#each data.results as result}
			<Collapsible.Root
				bind:open={collapsible[result.ticket_id]}
				class="mt-10 w-full rounded border-1 p-2 transition duration-4000"
			>
				<div class="flex items-center justify-between space-x-4">
					<h2 class="text-left font-mono font-bold">
						#{result.ticket_id} - #{result.title}
					</h2>
					<Collapsible.Trigger
						class={buttonVariants({
							variant: 'ghost',
							size: 'sm',
							class: 'w-12 p-2'
						})}
					>
						<span
							class={[
								'icon-[solar--alt-arrow-up-linear] scale-150 transition',
								collapsible[result.ticket_id] && 'rotate-[-180deg]'
							]}
						>
						</span><span class="sr-only">Toggle</span></Collapsible.Trigger
					>
				</div>

				<Collapsible.Content forceMount>
					{#snippet child({ props, open })}
						{#if open}
							<div transition:slide {...props} class="mt-8 flex flex-row">
								<Chart.Container config={chartConfig} class="min-h-[200px] w-full flex-1/2">
									<BarChart
										data={chartData[result.ticket_id]}
										x="option"
										axis="x"
										series={[{ key: 'amount', color: chartConfig.option.color }]}
										bandPadding={0.2}
									/>
								</Chart.Container>
								<div class="flex-1/2">
									{#each new Set(result.estimates.map((e) => e.option).sort()) as opt}
										<div>
											<span class="font-bold">{opt}:</span>
											{#each result.estimates
												.filter((e) => e.option === opt)
												.map((e) => e.user_name) as name}
												{name}<span class="mr-0.5 last:hidden">,</span>
											{/each}
										</div>
									{/each}
								</div>
							</div>
						{/if}
					{/snippet}
				</Collapsible.Content>
			</Collapsible.Root>
		{/each}
	</div>
{/if}
