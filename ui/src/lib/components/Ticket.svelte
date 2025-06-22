<script lang="ts">
	import type { Ticket } from '$lib/model/ticket';

	export let ticket: Ticket;
	export let rating: number | null;

	const TICKET_ESTIMATION_OPTIONS = {
		0: '<span class="icon-[solar--cup-hot-linear]"></span>',
		1: '1',
		2: '2',
		3: '3',
		5: '5',
		8: '8',
		13: '13',
		25: '25',
		50: '50',
		100: '100'
	};
</script>

<div
	class="mb-4 rounded-md border-1 border-gray-100 bg-gradient-to-b from-gray-50 to-gray-100 p-2 shadow"
>
	<h2 class="mb-2 font-mono font-bold">#{ticket.iid} - {ticket.title}</h2>
	<div class="flex flex-row justify-center gap-x-2">
		{#each Object.keys(TICKET_ESTIMATION_OPTIONS) as option}
			{@const optionNumber = Number.parseInt(option) as keyof typeof TICKET_ESTIMATION_OPTIONS}
			{@const optionId = `rating-${ticket.iid}-${option}`}
			<label
				for={optionId}
				class={[
					'flex h-8 w-8 flex-col items-center justify-center rounded border-1 border-gray-200 bg-gray-100 p-2 shadow-sm',
					optionNumber !== rating && 'hover:border-green-900/25 hover:bg-green-900/25',
					optionNumber === rating && 'border-green-900 bg-green-900/50'
				]}
			>
				<input
					class="hidden"
					type="radio"
					name="rating"
					id={optionId}
					value={optionNumber}
					checked={optionNumber === rating}
					on:change={() => (rating = optionNumber)}
				/>
				{@html TICKET_ESTIMATION_OPTIONS[optionNumber]}
			</label>
		{/each}
	</div>
</div>
