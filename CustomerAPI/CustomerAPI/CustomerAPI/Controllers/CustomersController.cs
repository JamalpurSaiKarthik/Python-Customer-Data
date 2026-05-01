using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using CustomerAPI.Data;
using CustomerAPI.Models;

namespace CustomerAPI.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    public class CustomersController : ControllerBase
    {
        private readonly ApplicationDbContext _context;
        private readonly ILogger<CustomersController> _logger;

        public CustomersController(ApplicationDbContext context, ILogger<CustomersController> logger)
        {
            _context = context;
            _logger = logger;
        }

        // GET: api/Customers
        [HttpGet]
        public async Task<ActionResult<IEnumerable<Customer>>> GetCustomers()
        {
            return await _context.Customers.AsNoTracking().ToListAsync();
        }

        // GET: api/Customers/5
        [HttpGet("{id}", Name = "GetCustomer")]
        public async Task<ActionResult<Customer>> GetCustomer(int id)
        {
            var customer = await _context.Customers.AsNoTracking().FirstOrDefaultAsync(c => c.CustomerId == id);

            if (customer == null)
            {
                return NotFound();
            }

            return customer;
        }

        // POST: api/Customers
        [HttpPost]
        public async Task<ActionResult<Customer>> CreateCustomer(Customer customer)
        {
            _context.Customers.Add(customer);
            try
            {
                await _context.SaveChangesAsync();
            }
            catch (DbUpdateException ex)
            {
                _logger.LogError(ex, "Error creating customer");
                // If email uniqueness constraint violated, return conflict
                return Conflict(new { message = "Could not create customer. Possible duplicate email." });
            }

            return CreatedAtRoute("GetCustomer", new { id = customer.CustomerId }, customer);
        }

        // PUT: api/Customers/5
        [HttpPut("{id}")]
        public async Task<IActionResult> UpdateCustomer(int id, Customer updatedCustomer)
        {
            if (id != updatedCustomer.CustomerId)
            {
                return BadRequest();
            }

            var existing = await _context.Customers.FindAsync(id);
            if (existing == null)
            {
                return NotFound();
            }

            // Map fields
            existing.FirstName = updatedCustomer.FirstName;
            existing.LastName = updatedCustomer.LastName;
            existing.Email = updatedCustomer.Email;
            existing.Phone = updatedCustomer.Phone;
            existing.DateOfBirth = updatedCustomer.DateOfBirth;
            existing.Gender = updatedCustomer.Gender;
            existing.AddressLine1 = updatedCustomer.AddressLine1;
            existing.AddressLine2 = updatedCustomer.AddressLine2;
            existing.City = updatedCustomer.City;
            existing.State = updatedCustomer.State;
            existing.PostalCode = updatedCustomer.PostalCode;
            existing.Country = updatedCustomer.Country;

            try
            {
                await _context.SaveChangesAsync();
            }
            catch (DbUpdateException ex)
            {
                _logger.LogError(ex, "Error updating customer with id {CustomerId}", id);
                return Conflict(new { message = "Could not update customer. Possible duplicate email." });
            }

            return NoContent();
        }

        // DELETE: api/Customers/5
        [HttpDelete("{id}")]
        public async Task<IActionResult> DeleteCustomer(int id)
        {
            var existing = await _context.Customers.FindAsync(id);
            if (existing == null)
            {
                return NotFound();
            }

            _context.Customers.Remove(existing);
            await _context.SaveChangesAsync();

            return NoContent();
        }
    }
}
