<script lang="ts">
	import type { PageProps } from './$types';
	import { enhance } from '$app/forms';

	import { Button } from '$lib/components/ui/button/index';
	import { Label } from '$lib/components/ui/label/index';
	import { Input } from '$lib/components/ui/input/index';

	import Ticket from '$lib/components/ticket.svelte';

	import { toast } from 'svelte-sonner';

	let { data, form }: PageProps = $props();

	let user_name = $state('');

	let ratings = $state(Object.fromEntries(data.tickets.map((t) => [t.iid, null])));

	let json = $derived(
		JSON.stringify({
			estimates: data.tickets.map((t) => ({
				ticket_id: t.iid,
				title: t.title,
				user_name: user_name,
				option: ratings[t.iid]
			}))
		})
	);

	$effect(() => {
		if (form) {
			if (form.success) {
				toast.success('Estimates submitted!');
			} else {
				toast.error(`Error while submitting estimates!`);
			}
		}
	});
</script>

<h1 class="mb-16 scroll-m-20 text-4xl font-extrabold tracking-tight lg:text-5xl">
	Ticket Estimation
</h1>

<form method="POST" use:enhance>
	<Button type="submit" variant="submit">Submit Estimates</Button>
	<input type="hidden" name="user_name" value={user_name} />
	<input type="hidden" name="json" value={json} />
</form>

<div
	class="mx-auto my-8 flex w-fit flex-row gap-2 rounded border-1 border-gray-200 bg-gray-100 px-3 py-2 shadow"
>
	<Label for="user_name" class="font-bold">Name:</Label>
	<Input
		type="text"
		id="user_name"
		bind:value={user_name}
		required
		placeholder="Enter your name"
		class="rounded border-1 border-gray-200 bg-gray-100/25 px-2 py-1"
	/>
</div>

{#each data.tickets as ticket}
	{@const rating = ratings[ticket.iid]}
	{#if rating !== undefined}
		<Ticket {ticket} bind:rating={ratings[ticket.iid]} />
	{/if}
{/each}

<form method="POST">
	<Button type="submit" class="mt-4" variant="submit">Submit Estimates</Button>
	<input type="hidden" name="user_name" value={user_name} />
	<input type="hidden" name="json" value={json} />
</form>
