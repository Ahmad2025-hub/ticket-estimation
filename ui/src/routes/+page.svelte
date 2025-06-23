<script lang="ts">
	import type { PageProps } from './$types';
	import { env } from '$env/dynamic/public';

	import { Button } from '$lib/components/ui/button/index';
	import { Label } from '$lib/components/ui/label/index';
	import { Input } from '$lib/components/ui/input/index';

	import Ticket from '$lib/components/ticket.svelte';

	import { toast } from 'svelte-sonner';

	let { data }: PageProps = $props();

	let user_name = $state('nobody');

	let ratings = $state(Object.fromEntries(data.tickets.map((t) => [t.iid, null])));

	let API_URL = env.PUBLIC_API_URL ?? 'http://localhost:3000';

	async function submitEstimates() {
		const response = await fetch(`${API_URL}/ticket/submit_estimates`, {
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

		if (response.ok) {
			toast.success('Estimates submitted!');
		} else {
			toast.error(`Error while submitting estimates!`);
		}
	}
</script>

<h1 class="mb-16 scroll-m-20 text-4xl font-extrabold tracking-tight lg:text-5xl">
	Ticket Estimation
</h1>

<Button onclick={submitEstimates} variant="submit">Submit Estimates</Button>

<div
	class="mx-auto my-8 flex w-fit flex-row gap-2 rounded border-1 border-gray-200 bg-gray-100 px-3 py-2 shadow"
>
	<Label for="user_name" class="font-bold">Name:</Label>
	<Input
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

<Button onclick={submitEstimates} class="mt-4" variant="submit">Submit Estimates</Button>
