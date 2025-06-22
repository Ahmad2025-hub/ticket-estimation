<script lang="ts">
	import type { PageProps } from './$types';
	import { env } from '$env/dynamic/public';

	import Ticket from '$lib/components/Ticket.svelte';

	let { data }: PageProps = $props();

	let user_name = $state('nobody');

	let ratings = $state(Object.fromEntries(data.tickets.map((t) => [t.iid, null])));

	let API_URL = env.PUBLIC_API_URL ?? 'http://localhost:3000';

	async function submitEstimates() {
		await fetch(`${API_URL}/ticket/submit_estimates`, {
			method: 'POST',
			headers: {
				'Content-Type': 'application/json'
			},
			body: JSON.stringify({
				estimates: data.tickets.map((t) => ({
					ticket_id: t.iid,
					title: t.title,
					user_name: user_name,
					option: ratings[t.iid]
				}))
			})
		});
	}
</script>

<div class="m-auto w-1/2 p-4 text-center">
	<h1 class="mb-8 text-3xl font-bold">Ticket Estimation</h1>

	<button
		onclick={submitEstimates}
		class="mt-4 rounded border-1 border-green-300 bg-linear-to-b from-green-300/75 to-green-300 px-4 py-2 font-bold shadow hover:from-green-200/75 hover:to-green-200"
		>Submit Estimates</button
	>

	<div class="mx-auto my-8 w-fit rounded border-1 border-gray-200 bg-gray-100 px-3 py-2 shadow">
		<label for="user_name" class="mr-4">Name:</label>
		<input
			type="text"
			id="user_name"
			bind:value={user_name}
			class="rounded border-1 border-gray-200 bg-gray-100/25 px-2 py-1"
		/>
	</div>

	{#each data.tickets as ticket}
		{@const rating = ratings[ticket.iid]}
		{#if rating !== undefined}
			<Ticket {ticket} bind:rating={ratings[ticket.iid]} />
		{/if}
	{/each}

	<button
		onclick={submitEstimates}
		class="m-4 rounded border-1 border-green-300 bg-linear-to-b from-green-300/75 to-green-300 px-4 py-2 font-bold shadow hover:from-green-200/75 hover:to-green-200"
		>Submit Estimates</button
	>
</div>
